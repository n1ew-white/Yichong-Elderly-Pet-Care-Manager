# 颐宠·老年宠物颐养管家 - 部署配置文档

## 1. 快速开始

### 1.1 环境要求

| 软件 | 版本要求 | 说明 |
|-----|---------|-----|
| Python | 3.8+ | 开发语言 |
| pip | 20.0+ | 包管理工具 |
| SQLite | 3.3+ | 数据库（内置，无需额外安装） |

### 1.2 一键启动

```bash
# 进入项目目录
cd D:\Project\py-test\test\a-project

# 安装依赖
pip install -r requirements.txt

# 启动服务
python app.py
```

启动成功后访问：**http://localhost:5000**

---

## 2. 配置说明

### 2.1 配置文件结构

项目配置通过环境变量或直接修改 `app.py` 中的配置项进行管理：

```python
# app.py 中的配置项
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here')
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'your-jwt-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///yichong.db')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)
```

### 2.2 环境变量配置

| 环境变量名 | 默认值 | 说明 |
|-----------|-------|-----|
| `SECRET_KEY` | `your-secret-key-here` | Flask应用密钥 |
| `JWT_SECRET_KEY` | `your-jwt-secret-key` | JWT签名密钥 |
| `DATABASE_URL` | `sqlite:///yichong.db` | 数据库连接URL |
| `FLASK_ENV` | `development` | 运行环境（development/production） |
| `PORT` | `5000` | 服务端口 |

### 2.3 在Windows上设置环境变量

**方法一：临时设置（当前会话有效）**
```powershell
$env:SECRET_KEY="your-strong-secret-key"
$env:JWT_SECRET_KEY="your-jwt-secret-key"
$env:PORT="5000"
```

**方法二：永久设置**
```powershell
# 设置用户级环境变量
setx SECRET_KEY "your-strong-secret-key"
setx JWT_SECRET_KEY "your-jwt-secret-key"
setx PORT "5000"
```

设置完成后需要重新打开终端。

---

## 3. 详细部署步骤

### 3.1 开发环境部署

**步骤1：安装Python**
- 下载地址：https://www.python.org/downloads/
- 选择 Python 3.8 或更高版本
- 安装时勾选 "Add Python to PATH"

**步骤2：克隆项目**
```bash
git clone <项目仓库地址>
cd a-project
```

**步骤3：安装依赖**
```bash
pip install -r requirements.txt
```

**步骤4：配置数据库**
- SQLite数据库无需额外配置
- 首次启动时会自动创建数据库文件 `yichong.db`

**步骤5：启动服务**
```bash
python app.py
```

**步骤6：验证服务**
```bash
# 检查服务是否正常运行
curl http://localhost:5000/api/health
```

预期响应：
```json
{"status": "healthy", "message": "YiChong API is running"}
```

### 3.2 生产环境部署

#### 3.2.1 使用Gunicorn（Linux/Unix）

```bash
# 安装gunicorn
pip install gunicorn

# 启动生产服务器
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### 3.2.2 使用Nginx作为反向代理

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /static {
        alias /path/to/a-project/static;
    }
}
```

#### 3.2.3 使用Windows服务（推荐）

**安装pywin32**
```bash
pip install pywin32
```

**创建服务脚本 `service.py`**
```python
import win32serviceutil
import win32service
import win32event
import servicemanager
import socket
import sys
import os

class YiChongService(win32serviceutil.ServiceFramework):
    _svc_name_ = "YiChongService"
    _svc_display_name_ = "颐宠老年宠物颐养管家"
    _svc_description_ = "提供老年宠物健康管理服务"

    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)
        socket.setdefaulttimeout(60)
        self.stop_requested = False

    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.hWaitStop)
        self.stop_requested = True

    def SvcDoRun(self):
        servicemanager.LogMsg(servicemanager.EVENTLOG_INFORMATION_TYPE,
                              servicemanager.PYS_SERVICE_STARTED,
                              (self._svc_name_, ''))
        self.main()

    def main(self):
        os.chdir(r'D:\Project\py-test\test\a-project')
        from app import app
        app.run(host='0.0.0.0', port=5000, debug=False)

if __name__ == '__main__':
    if len(sys.argv) == 1:
        servicemanager.Initialize()
        servicemanager.PrepareToHostSingle(YiChongService)
        servicemanager.StartServiceCtrlDispatcher()
    else:
        win32serviceutil.HandleCommandLine(YiChongService)
```

**安装服务**
```bash
python service.py install
```

**启动服务**
```bash
python service.py start
```

**停止服务**
```bash
python service.py stop
```

---

## 4. 数据库管理

### 4.1 数据库初始化

首次启动时，系统会自动创建数据库和所有表结构。

### 4.2 数据库备份

```bash
# 备份数据库
sqlite3 yichong.db ".backup yichong_backup.db"

# 恢复数据库
sqlite3 yichong.db ".restore yichong_backup.db"
```

### 4.3 查看数据库内容

```bash
sqlite3 yichong.db

# 查看所有表
.tables

# 查询用户表
SELECT * FROM users;

# 退出
.exit
```

---

## 5. 常见问题

### 5.1 端口被占用

**问题**：`OSError: [WinError 10048] 通常每个套接字地址(协议/网络地址/端口)只允许使用一次。`

**解决方案**：
```bash
# 查找占用端口的进程
netstat -ano | findstr ":5000"

# 终止进程（替换PID为实际进程ID）
taskkill /F /PID <PID>

# 或者使用其他端口
setx PORT "5001"
python app.py
```

### 5.2 依赖安装失败

**问题**：`ERROR: Could not find a version that satisfies the requirement xxx`

**解决方案**：
```bash
# 升级pip
python -m pip install --upgrade pip

# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 5.3 数据库连接失败

**问题**：`sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) unable to open database file`

**解决方案**：
```bash
# 确保项目目录有写入权限
# 检查数据库路径是否正确
# 确保磁盘空间充足
```

### 5.4 JWT认证失败

**问题**：`401 Unauthorized`

**解决方案**：
- 确保请求头包含 `Authorization: Bearer <token>`
- 检查JWT_SECRET_KEY是否正确配置
- 检查token是否过期

---

## 6. 配置检查清单

| 检查项 | 说明 | 状态 |
|-------|-----|-----|
| Python版本 | ≥3.8 | ✅ |
| 依赖安装 | pip install -r requirements.txt | ✅ |
| SECRET_KEY | 已配置 | ⬜ |
| JWT_SECRET_KEY | 已配置 | ⬜ |
| 端口配置 | 确认端口未被占用 | ⬜ |
| 数据库权限 | 目录有读写权限 | ⬜ |

---

## 7. 测试验证

### 7.1 API测试

```bash
# 健康检查
curl http://localhost:5000/api/health

# 获取医生列表
curl http://localhost:5000/api/doctors

# 获取营养推荐
curl http://localhost:5000/api/nutrition/foods

# 获取临终关怀服务
curl http://localhost:5000/api/hospice/services
```

### 7.2 前端测试

1. 打开浏览器访问 http://localhost:5000
2. 检查首页是否正常显示
3. 测试各个功能模块：
   - 添加宠物
   - 添加慢病记录
   - AI诊断
   - 社区发帖

---

**文档版本**：v1.0  
**创建日期**：2025年3月  
**适用项目**：颐宠·老年宠物颐养管家