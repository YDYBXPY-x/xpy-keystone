# 故障排查索引

## 反馈时请提供

- 模块版本和模块管理器版本。
- 设备型号、Android 版本、ROM 与 Root 方案。
- 完整的现象、复现步骤和预期结果。
- WebUI 显示的状态及已尝试的处理。
- 已脱敏的诊断包或截图。

## 先查看对应专题

- [首次打开与连接状态](/guide/first-run)
- [证书与 Keybox](/guide/keybox)
- [应用作用域](/guide/app-scope)
- [备份与恢复](/guide/backup)
- [认证、KeyMint 与 SOTER 故障排查](./integrity-and-soter)
- [常见问题](/faq/)

## 数据保护

公开反馈前移除 Keybox 私钥、账号、设备序列号和可识别个人的信息。不要为排查普通同步问题清除 `/data/adb/omk` 或 KeyMint 持久状态；先导出诊断并保留现有备份。
