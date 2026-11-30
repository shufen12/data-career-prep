import pandas as pd
def run_road_test_pipeline(file_path):
    try:
            df = pd.read_csv(file_path,header=0,names=['frame_id', 'car_model', 'weather', 'sensor', 'speed', 'min_ttc', 'is_aeb'],sep=';')
            # print(df.head())
            df = df.drop_duplicates(subset=['frame_id'],keep='last')
            df = df.reset_index(drop=True)
            df['speed'] = pd.to_numeric(df['speed'], errors='coerce')
            df['min_ttc'] = pd.to_numeric(df['min_ttc'], errors='coerce')
            # print(df)
            df['weather'] = df['weather'].ffill()
            df['speed'] = df['speed'].fillna(round(df['speed'].mean(),1))
            df = df.dropna(subset=['min_ttc'])
            df = df.reset_index(drop=True)
            # print(df)
            if (df['is_aeb'].rolling(2).sum() == 2).any() :
                print(df.loc[df['is_aeb'].rolling(2).sum() == 2, 'frame_id'])
            dg_df = df[(df['car_model'].isin(['Aion','ByD'])) &(df['min_ttc'] < 1.0)]
            dg_df = dg_df.sort_values(by='min_ttc', ascending=True)
            dg_df = dg_df.reset_index(drop=True)
            # print(dg_df)
            print(df['car_model'].nunique())
            print(df['speed'].describe())
            print(df)
            print(round(df.pivot_table(values='speed', index='weather', columns='sensor', aggfunc='mean'),1))
            df.to_csv('out/day11_road_clean.csv',index=False,encoding='utf-8-sig')
            dg_df.to_csv('out/day11_high_risk.csv',index=False,encoding='utf-8-sig')

    except FileNotFoundError:
        print(f"文件 '{file_path}' 不存在。")
        return None
    


if __name__ == "__main__":
    file_path1 = "data/road_test_raw.txt"
    file_path2 = "data/road_test_2.csv"
    run_road_test_pipeline(file_path1)
    run_road_test_pipeline(file_path2)