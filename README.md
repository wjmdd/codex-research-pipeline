# Codex Research Pipeline

这是一个把科研工作拆成可审计阶段的 Codex skill/plugin 原型。它覆盖问题发现、证据筛选、研究记录、Lean 验证和交付打包。界面是一个不依赖外部前端库的独立本地面板。

## 安装

把整个 `codex-research-pipeline` 目录复制到 `$CODEX_HOME/skills/`（通常是 `~/.codex/skills/`），重新打开 Codex 后可用 `$codex-research-pipeline` 调用。

## 使用

```text
使用 $codex-research-pipeline，从一个具体研究方向发现候选问题，保留来源与日期，筛选原创性和可行性，完成证明后运行 Lean 验证，并准备一个可审阅的交付包。
```

打开独立界面：

```bash
python3 -m http.server 8787 --directory ui
```

然后访问 `http://127.0.0.1:8787`。面板中的状态可以导出为 JSON，论文草稿、GitHub 项目和项目压缩包按钮用于生成本地交付记录。外部 GitHub 推送仍需用户明确选择并提供凭据。

## Lean 验证

在 Lean 项目目录中运行：

```bash
python3 scripts/run_lean_check.py \
  --project /path/to/lean-project \
  --source lean/NewResult.lean \
  --output lean-check.json
```

脚本记录 Lean 的命令、退出码、标准输出和错误输出，并拒绝包含 `sorry` 或 `admit` 的结果。脚本不会把编译成功自动解释为完整数学论文，研究者仍需要审查假设、定理边界和 `#print axioms` 输出。

## 示例

目录中的 `alternating_chain_quantitative_rigidity.lean` 是面板里预置的示例证明文件，用于演示从候选问题到可复核 Lean 结果的状态流转。
