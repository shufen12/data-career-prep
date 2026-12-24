import pandas as pd
from nuscenes.nuscenes import NuScenes
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv('out/nuscenes_m9_kinematics.csv',encoding='utf-8-sig')

#模块A
ji_sha = df[(df['scene_name'] == 'scene-0103') & (df['frame_idx'] >= 11) & (df['frame_idx'] <= 15)]
ji_sha = ji_sha.sort_values('frame_idx',ascending=True).reset_index(drop=True)
print(ji_sha[['frame_idx', 'dt_s', 'ego_speed_kmh', 'ego_acc_mps2']].round(3).to_string(index=False))
nuse = NuScenes(version='v1.0-mini',dataroot='c:/nuscenes_data',verbose=False)

start_sd_token = nuse.get('sample',ji_sha.iloc[0]['sample_token'])['data']['LIDAR_TOP']
end_sd_token = nuse.get('sample',ji_sha.iloc[-1]['sample_token'])['data']['LIDAR_TOP']
cur_token = start_sd_token
sweep_row = []
while cur_token != '':
    sd = nuse.get('sample_data',cur_token)
    ego_pose = nuse.get('ego_pose',sd['ego_pose_token'])
    timestamp_s = ego_pose['timestamp'] / 1e6
    ego_pose_x = ego_pose['translation'][0]
    ego_pose_y = ego_pose['translation'][1]
    is_key_frame = sd['is_key_frame']
    sweep_row.append([timestamp_s,ego_pose_x,ego_pose_y,is_key_frame])
    if cur_token == end_sd_token: 
        break
    cur_token = sd['next']
df_sweep = pd.DataFrame(sweep_row,columns=['timestamp_s','ego_pose_x','ego_pose_y','is_key_frame'])
# print(df_sweep)
df_sweep['dt_s'] = df_sweep['timestamp_s'].diff()
df_sweep['ego_speed_kmh'] = (df_sweep['ego_pose_x'].diff()**2 + df_sweep['ego_pose_y'].diff()**2)**0.5/ df_sweep['dt_s'] * 3.6
df_sweep['ego_acc_mps2'] = df_sweep['ego_speed_kmh'].diff() / (df_sweep['dt_s'] * 3.6)
assert len(df_sweep) == 39
assert (df_sweep['dt_s'].dropna() > 0).all()
print(f'平均时间间隔：{df_sweep['dt_s'].mean():.3f}s\t初速度：{df_sweep.iloc[1]['ego_speed_kmh']:.3f}\t末速度：{df_sweep.iloc[-1]['ego_speed_kmh']:.3f}\t加速度中位数：{df_sweep['ego_acc_mps2'].median():.3f}m/s^2')

peak_cam12 = nuse.get('sample',ji_sha.iloc[1]['sample_token'])['data']['CAM_FRONT']
nuse.render_sample_data(peak_cam12, out_path="out/m9_brake_f12.png")

peak_cam13 = nuse.get('sample',ji_sha.iloc[2]['sample_token'])['data']['CAM_FRONT']
nuse.render_sample_data(peak_cam13, out_path="out/m9_brake_f13.png")

peak_cam14 = nuse.get('sample',ji_sha.iloc[3]['sample_token'])['data']['CAM_FRONT']
nuse.render_sample_data(peak_cam14, out_path="out/m9_brake_f14.png")
plt.close('all')

#模块B
df_b = df[(df['ego_speed_mps'] >= 2.0) & (df['min_ped_dist'] < 5.0)]
top3 = df_b.sort_values('min_ped_dist',ascending=True).reset_index(drop=True).head(3)
print(f'top3：{top3[["scene_name", "frame_idx", "ego_speed_kmh","min_ped_dist","description"]].round(3).to_string(index=False)}')

for rank, token in enumerate(top3['sample_token'], start=1):
    cam_token = nuse.get('sample', token)['data']['CAM_FRONT']
    nuse.render_sample_data(cam_token, out_path=f"out/m9_ped_top{rank}.png")
    plt.close('all')

#模块C
df['min_obj_dist'] = df[['min_ped_dist', 'min_two_wheeler_dist','min_four_wheeler_dist']].min(axis=1)
df['approx_ttc_s'] = (df['min_obj_dist'] / df['ego_speed_mps']).where(df['ego_speed_mps'] >= 2.0)
df['moving_near_ped'] = (df['min_ped_dist'] < 5.0) & (df['ego_speed_mps'] >= 2.0)
df['moving_near_four'] = (df['min_four_wheeler_dist'] < 5.0) & (df['ego_speed_mps'] >= 2.0)
summary = df.groupby(['scene_name','location']).agg(
    frame_cnt=('sample_token','count'),
    valid_speed_cnt=('ego_speed_mps','count'),
    min_approx_ttc_s=('approx_ttc_s', 'min'),
    total_dist_km = ('ds_m','sum'),
    avg_speed_kmh = ('ego_speed_kmh','mean'),
    max_speed_kmh = ('ego_speed_kmh','max'),
    low_speed_cnt = ('slow','sum'),
    heavy_occluded_sum = ('heavy_occluded_count','sum'),
    ann_sum = ('ann_count','sum'),
    hard_brake_cnt = ('is_hard_brake','sum'),
    moving_near_ped_cnt = ('moving_near_ped','sum'),
    moving_near_four_cnt = ('moving_near_four','sum')
).reset_index()
summary['total_dist_km'] = summary['total_dist_km'] / 1000
summary['low_speed_ratio'] = summary['low_speed_cnt'] / summary['valid_speed_cnt']
summary['heavy_occluded_ratio'] = summary['heavy_occluded_sum'] / summary['ann_sum']

assert len(summary) == 10 
assert summary['frame_cnt'].sum() == 404
assert ((df['approx_ttc_s'].isna()) | (df['approx_ttc_s'] > 0)).all()
assert ((summary['low_speed_ratio'] >= 0) & (summary['low_speed_ratio'] <= 1)).all()
assert ((summary['heavy_occluded_ratio'] >= 0) & (summary['heavy_occluded_ratio'] <= 1)).all()
print(summary.round(3).to_string(index=False))
summary.to_csv('out/nuscenes_m9_scene_summary.csv',index=False,encoding='utf-8-sig')

#模块D
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

t0 = df_sweep['timestamp_s'].iloc[0]
t_20hz = df_sweep['timestamp_s'] - t0
t_2hz = ji_sha['timestamp_s'] - t0
avg_dec_20hz = (df_sweep['ego_speed_kmh'].iloc[-1] - df_sweep['ego_speed_kmh'].iloc[1]) / 3.6 / (
    df_sweep['timestamp_s'].iloc[-1] - df_sweep['timestamp_s'].iloc[1]
)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 7.2), sharex=True, dpi=180)
fig.patch.set_facecolor('#FFFFFF')

# 上图：速度曲线
ax1.plot(t_20hz.iloc[1:], df_sweep['ego_speed_kmh'].iloc[1:], color='#1D4ED8', lw=2.0, alpha=0.9, label='20Hz sweeps 高频轨迹 (38段, dt≈0.05s)')
ax1.plot(t_2hz, ji_sha['ego_speed_kmh'], color='#DC2626', lw=1.8, ls='--', marker='o', ms=7, zorder=5, label='2Hz 关键帧 (第11-15帧)')
for _, r in ji_sha.iterrows():
    ax1.annotate(
        f"f{int(r['frame_idx'])}: {r['ego_speed_kmh']:.1f}",
        xy=(r['timestamp_s'] - t0, r['ego_speed_kmh']),
        xytext=(0, 9),
        textcoords='offset points',
        ha='center',
        fontsize=8.5,
        color='#991B1B',
        fontweight='bold',
    )
ax1.set_ylabel('自车车速 (km/h)', fontsize=10.5)
ax1.set_title('scene-0103 急减速三证复核：2Hz 关键帧 vs 20Hz sweeps 运动学对比', fontsize=12.5, fontweight='bold', pad=12)
ax1.grid(True, ls=':', alpha=0.45)
ax1.legend(loc='upper right', frameon=True, fontsize=9)
ax1.set_ylim(4, 33)

# 下图：加速度曲线
ax2.plot(t_20hz.iloc[2:], df_sweep['ego_acc_mps2'].iloc[2:], color='#60A5FA', lw=1.4, marker='.', ms=4, alpha=0.85, label='20Hz 未滤波单帧差分（微分放大定位噪声）')
ax2.plot(t_2hz, ji_sha['ego_acc_mps2'], color='#DC2626', lw=2.0, marker='o', ms=6.5, zorder=5, label='2Hz 关键帧加速度')
ax2.axhline(-3.0, color='#B91C1C', lw=1.3, ls='--', label='急刹判定阈值 (-3.0 m/s²)')
ax2.axhline(avg_dec_20hz, color='#0F766E', lw=1.5, ls='-.', label=f'20Hz 整段平均减速度 ({avg_dec_20hz:.2f} m/s²)')
f13_t = ji_sha.loc[ji_sha['frame_idx'] == 13, 'timestamp_s'].iloc[0] - t0
f13_a = ji_sha.loc[ji_sha['frame_idx'] == 13, 'ego_acc_mps2'].iloc[0]
ax2.annotate(
    '第13帧 dt=0.399s\n2Hz=-3.25 m/s²',
    xy=(f13_t, f13_a),
    xytext=(f13_t + 0.16, -6.2),
    arrowprops=dict(arrowstyle='->', color='#991B1B', lw=1.2),
    fontsize=8.8,
    color='#991B1B',
    bbox=dict(boxstyle='round,pad=0.3', fc='#FEF2F2', ec='#FCA5A5'),
)
ax2.set_xlabel('相对第 11 帧经过时间 (s)', fontsize=10.5)
ax2.set_ylabel('纵向加速度 (m/s²)', fontsize=10.5)
ax2.grid(True, ls=':', alpha=0.45)
ax2.legend(loc='lower left', frameon=True, fontsize=8.5, ncol=2)
ax2.set_ylim(-8.5, 4.0)

plt.tight_layout()
plt.savefig('out/m9_brake_2hz_vs_20hz.png', dpi=180, bbox_inches='tight')
plt.close('all')