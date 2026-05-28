# 🐾 颐宠·老年宠物颐养管家

> 守护老年宠物的健康与幸福
> 希望此项目能帮到毛孩纸们

## 🌟 项目亮点

### 🎯 解决的问题
- **老年宠物慢病管理困难**：缺乏系统化追踪工具，宠主难以科学管理宠物慢性病
- **AI健康诊断缺失**：无法及时发现健康风险，延误治疗时机
- **临终关怀服务分散**：缺乏标准化、专业化的告别服务体系

### 💡 核心功能
1. **🩺 慢病管理系统** - 心脏病、肾病、关节炎、糖尿病等慢性病完整管理
2. **🤖 AI健康诊断** - 症状分析、风险评估、营养分析三位一体
3. **📊 智能健康报告** - 自动生成月度健康评估报告
4. **🍽️ 个性化营养推荐** - 根据宠物情况推荐专属饮食方案
5. **💝 临终关怀服务** - 居家照护、疼痛管理、告别仪式、纪念钻石
6. **👨‍⚕️ 在线问诊** - 专业兽医在线咨询
7. **👥 社区交流** - 老年宠物主人互助社区

### 💰 市场潜力
- **老年宠物护理市场**：约630亿元规模
- **临终关怀市场**：约85.6亿元规模
- **目标用户**：养有7岁以上老年宠物的宠主

---

## 🚀 快速开始

### 环境要求
- Python 3.8+
- pip 20.0+

### 一键启动

```bash
# 进入项目目录
cd D:\Project\py-test\test\a-project

# 安装依赖
pip install -r requirements.txt

# 启动服务
python app.py
```

访问地址：**http://localhost:5000**

---

## 📁 项目结构

```
a-project/
├── app.py              # Flask后端主应用
├── models.py           # 数据库模型定义
├── index.html          # 前端页面（完整功能）
├── requirements.txt    # Python依赖清单
├── test_api.py         # API测试脚本
├── PRD.md              # 产品需求文档
├── TECHNICAL.md        # 技术文档
├── DEPLOYMENT.md       # 部署配置文档
└── yichong.db          # SQLite数据库
```

---

## 🔧 配置说明

### 环境变量

| 变量名 | 默认值 | 说明 |
|-------|-------|-----|
| `SECRET_KEY` | `your-secret-key-here` | Flask应用密钥 |
| `JWT_SECRET_KEY` | `your-jwt-secret-key` | JWT签名密钥 |
| `DATABASE_URL` | `sqlite:///yichong.db` | 数据库连接URL |
| `PORT` | `5000` | 服务端口 |

### 设置环境变量（Windows）

```powershell
$env:SECRET_KEY="your-strong-secret-key"
$env:JWT_SECRET_KEY="your-jwt-secret-key"
$env:PORT="5000"
```

---

## 📡 API接口

### 健康检查
```bash
curl http://localhost:5000/api/health
```

### 用户认证
```bash
curl -X POST http://localhost:5000/api/user/login \
  -H "Content-Type: application/json" \
  -d '{"openid": "test_user"}'
```

### 获取医生列表
```bash
curl http://localhost:5000/api/doctors
```

### 获取营养推荐
```bash
curl http://localhost:5000/api/nutrition/foods
```

---

## 🛠️ 技术栈

| 分类 | 技术 | 版本 |
|-----|-----|-----|
| 语言 | Python | 3.8+ |
| 框架 | Flask | 2.3+ |
| 数据库 | SQLite | 3.3+ |
| 认证 | JWT | 4.5+ |
| ORM | SQLAlchemy | 2.0+ |
| 前端 | HTML5 + JavaScript | - |

---

## 📄 文档目录

| 文档 | 说明 |
|-----|-----|
| `PRD.md` | 产品需求文档 |
| `TECHNICAL.md` | 技术架构文档 |
| `DEPLOYMENT.md` | 部署配置文档 |

---

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

---

**版本**：v2.0  
**创建日期**：2025年3月  
**许可证**：MIT License