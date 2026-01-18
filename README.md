API Key 收集器
- 管理登录: http://127.0.0.1:5000/admin/login
- 本示例使用环境变量中的 ADMIN_PASSWORD 做简单认证，不适合高风险生产环境。建议在生产使用 HTTPS、强密码、密钥加密存储和更完善的认证方案。
安全说明：

- 默认 sqlite 文件在 data/api_keys.db
数据库：
- 提交页面: http://127.0.0.1:5000/submit
