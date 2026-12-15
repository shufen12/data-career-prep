-- Day 24｜M7 SQL 6：主流品牌「3 年内自动挡 7 座+」供给缺口（红区｜零 AI 独立完成）
with df1 as (
    select
    brand,
    count(*) as brand_cnt
    from used_cars
    group by brand
    having count(*)>=300
),
df2 as (
    select
    brand,
    count(*) as seg_cnt,
    round(1.0*count(*) / sum(count(*)) over(),4) as mkt_seg_share,
    round(avg(selling_price), 0) as seg_avg_price
    from used_cars
    where vehicle_age <= 3
    and transmission_type = 'Automatic'
    and seats >= 7
    group by brand
)
select
d1.brand,
d1.brand_cnt,
coalesce(d2.seg_cnt,0) as seg_cnt,
coalesce(d2.mkt_seg_share,0) as mkt_seg_share,
round(coalesce(1.0*d2.seg_cnt,0)/d1.brand_cnt,4) as seg_share,
d2.seg_avg_price
from df1 as d1
left join df2 as d2
on d1.brand = d2.brand
order by d1.brand_cnt desc;

--在这些个品牌里面，符合条件最多的是Toyota（含有51/788），另外Mahindra（16/998）,ford(10/775),Mercedes-Benz(7/331)也有一些车源。
--但是：① 12 个主流品牌中 5 个完全 0 供给（含体量第 2 的 Hyundai 2,951 台），第 1 大品牌 Maruti 也仅占 0.12%；
  --    ② Toyota 独占 51/97（52.6%）供给极度集中，且价位断层极大（Maruti 99 万 → Mahindra 173 万 → Toyota 247 万 → Mercedes-Benz 704 万；Honda 仅 1 台样本无定价参考性）。
--其余一些品牌车没有改类型的车源可能是因为原厂家并不生成该类型的车型，又或者是当时进货的时候没有买该品牌这种类型的车
--下一步查这 5 个 0 供给品牌全表（放开 3 年/自动挡限制）有没有 7 座车，就能立刻区分是“产品线缺失”还是“平台采购漏采”。
--按预算分层推现有库存（100–150 万推 Maruti/Tata，170–300 万主推 Mahindra/Toyota/Ford），
--收车端优先围绕已验证有货的 Toyota/Mahindra/Ford 扩充 150–300 万区间供给，
--暂不盲目向 0 供给的 5 个品牌下收车指标（待验证全表 7 座车型基盘后再定）。