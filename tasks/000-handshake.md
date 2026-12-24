# 000 联调：确认协作链路可用

- 执行分支：`devin/000-handshake`
- 前置任务：无

## 目标

确认 Devin 能读取任务、运行代码、推送分支和提交报告。本题不涉及业务功能。

## 要求

1. 阅读 `AGENTS.md`。
2. 新建 `scripts/check_tasks.py`，只用 Python 标准库。从仓库根目录运行 `python3 scripts/check_tasks.py` 时：
   - 遍历 `tasks/*.md`，按文件名排序，每个任务输出一行：`<编号> <状态>`。编号是文件名第一个 `-` 之前的部分。
   - `reports/<编号>.md` 存在时状态为 `reported`，否则为 `pending`。
   - 正常结束时退出码为 0；`tasks/` 目录不存在时，向 stderr 输出错误信息，退出码为 1。
3. 新建 `reports/000.md`，按 `AGENTS.md` 的格式填写，并补充：
   - 操作系统、Python、Node、Git 的版本；没有安装的写“未安装”。
   - 对协作约定的疑问或修改建议；没有就写“无”。

## 验收标准

- [ ] 从仓库根目录运行脚本，输出包含 `000 reported`，退出码为 0。
- [ ] 临时移走 `reports/000.md` 后再运行，输出包含 `000 pending`（验证后恢复文件）。
- [ ] 在没有 `tasks/` 的空目录中运行该脚本，stderr 有错误信息，退出码为 1。
- [ ] 与指挥分支相比，只新增了 `scripts/check_tasks.py` 和 `reports/000.md`。
