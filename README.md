# cfdatas-results

CFData 优选 IP 测速结果仓库。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `HK.txt` / `JP.txt` / `SG.txt` / `US.txt`（不带后缀） | 原生未优选的 IP 地址 |
| `*-results.txt` | 用电脑跑测过的结果 |
| `*-best.txt`（`HK-best.txt` / `SG-best.txt` / `JP-best.txt` / `US-best.txt`） | 手机 App 跑测后，按地区分配的最优结果（每地区延迟最低前 20 条） |
| `cfdata-ipport.txt` | 手机跑测后转换的结果（`IP:端口#数据中心-地区-延迟ms`，供 edgetunnel 拉取） |
| `*.csv` | 跑测未转换的原始结果 |

## 自动转换

上传 `*.csv` 后，GitHub Actions 会自动运行 `convert.py`：筛掉连接失败率不为 0 的、按延迟排序，生成 `cfdata-ipport.txt`（前 100 条），并按 csv 中的地区字段分配到对应的 `*-best.txt`。
