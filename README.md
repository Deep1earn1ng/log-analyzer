# log-analyzer

服务日志分析小工具，用于测试期间快速定位异常。

> 个人练习项目。内网环境没有 ELK 的时候，一个脚本比人眼翻日志快得多。

## 能做什么

- 统计 ERROR / WARN / INFO 数量
- 提取出现最多的异常类型
- 找出耗时最长的请求
- 按时间窗口统计错误率

## 用法

```bash
python analyze.py --file sample.log
python analyze.py --file sample.log --top 10 --pattern ERROR
```

## 输出示例

```
总行数: 200
ERROR: 12  WARN: 25  INFO: 163
Top 3 异常:
  1. NullPointerException x5
  2. TimeoutException x4
  3. SQLException x3
最慢请求:
  GET /api/qa 耗时 8342ms
```

## 待完成

- [ ] 支持按时间窗口聚合
- [ ] 支持输出 HTML 报告
