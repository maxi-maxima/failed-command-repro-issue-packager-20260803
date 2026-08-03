# 失败命令复现 Issue 打包器

## 解决的痛点
失败命令需要变成可分享的 Issue，但原始终端记录常含密钥且缺少复现结构。

## 为什么现在值得做
AI Agent 与开发者都需要安全、紧凑、可复现的失败报告。

## 安装 / 运行
需要 Python 3.9+，无第三方依赖。

```bash
python *.py --help
python failed-command-repro-issue-packager-20260803.py examples/failure.txt --command "deploy --token=abc123" --exit-code 42
python self_check.py
```

## 退出码捕获
已知失败进程退出状态时可添加 `--exit-code N`。生成的 Issue 正文会在环境信息中包含该值，JSON 输出也会暴露 `exit_code` 字段，便于自动化处理。

## 示例
查看 `examples/` 中的输入文件和期望输出。

## 路线图
- 直接创建 GitHub Issue
- 捕获退出码
- 自定义脱敏规则

## 许可证
MIT
