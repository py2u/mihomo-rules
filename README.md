# mihomo-rules

基于 [hcloudlab/Hrules](https://github.com/hcloudlab/Hrules) 与 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 定制的自托管 Mihomo 规则仓库。

## 定制特性

- **全量自托管**：所有场景规则（`mihomo/scenes/*.yaml`）与 `.mrs` 国内数据库（`mihomo/geo/*.mrs`）均托管在本仓库，减少外部依赖变动风险。
- **精简策略组**：移除金融服务分组及相关规则，保留 `⚡ 最低延迟 [自动]`、`🌐 海外应用 [场景]`、`📺 流媒体 [场景]`、`🤖 AI 服务 [场景]`、`🚀 漏网之鱼 [自选]`，并统一过滤信息节点。
- **防 DNS 泄露**：开启 `respect-rules: true`、禁用 `dns.ipv6`、清空 `fallback`，国内域名通过 `nameserver-policy` + `direct-nameserver` 本地解析，海外与未知域名全部经代理走加密 DoH。
- **国内稳定直连**：补充全量 `geosite-cn.mrs`，且兜底 `hrules-cn-ip` 去掉 `no-resolve`，避免小众国内站/App 误走代理。

## 模板地址

- **3x-ui / Mihomo 完整模板**：
  ```text
  https://raw.githubusercontent.com/py2u/mihomo-rules/main/mihomo/hosts/3x-ui/hrules-custom.yaml
  ```
- **独立 DNS 配置**：
  ```text
  https://raw.githubusercontent.com/py2u/mihomo-rules/main/mihomo/dns/hrules-custom.yaml
  ```

> [!NOTE]
> 如果你的订阅配置不是来自 3x-ui（不存在自动生成的 `PROXY` 策略组），请在使用前将模板各 `select` 组 `proxies` 中的 `- PROXY` 移除。

## 更新上游规则

运行以下脚本即可从上游重新拉取全部场景规则与 `.mrs` 文件：

```bash
python3 scripts/sync_upstream.py
```
