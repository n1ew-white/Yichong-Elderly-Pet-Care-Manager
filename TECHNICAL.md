# 颐宠·老年宠物颐养管家 - 技术文档

## 1. 技术架构

### 1.1 系统架构图

```mermaid
flowchart TB
    subgraph 客户端层
        A[微信小程序]
        B[H5移动端]
        C[Web管理后台]
    end
    
    subgraph 网关层
        D[API Gateway]
    end
    
    subgraph 业务层
        E[用户服务]
        F[宠物服务]
        G[慢病管理服务]
        H[AI诊断服务]
        I[订单服务]
        J[社区服务]
    end
    
    subgraph 数据层
        K[SQLite数据库]
        L[Redis缓存]
    end
    
    A --> D
    B --> D
    C --> D
    D --> E
    D --> F
    D --> G
    D --> H
    D --> I
    D --> J
    E --> K
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
    E --> L
    F --> L
```

### 1.2 技术选型

| 分类 | 技术 | 版本 | 选型理由 |
|-----|-----|-----|---------|
| 语言 | Python | 3.8+ | 开发效率高，生态成熟，适合快速迭代 |
| 框架 | Flask | 2.3+ | 轻量级Web框架，易于部署和扩展 |
| 数据库 | SQLite | 3.3+ | 轻量级嵌入式数据库，适合中小型项目，无需额外安装 |
| 认证 | JWT | 4.5+ | 无状态认证，适合分布式场景 |
| ORM | SQLAlchemy | 2.0+ | 成熟稳定的Python ORM框架 |
| 前端 | HTML5 + JavaScript | - | 原生开发，无框架依赖，性能优 |
| 跨域 | Flask-CORS | 4.0+ | 简化跨域配置 |

### 1.3 关键设计原则

1. **RESTful API设计**：遵循REST原则，使用标准HTTP方法
2. **无状态认证**：使用JWT token，服务端不保存会话状态
3. **单一职责**：每个API端点只处理一个业务逻辑
4. **错误处理**：统一的错误响应格式
5. **数据验证**：请求参数严格验证

---

## 2. 目录结构

```
a-project/
├── app.py                    # Flask应用入口
├── models.py                 # 数据库模型定义
├── index.html                # 前端主页面
├── requirements.txt          # Python依赖清单
├── test_api.py               # API测试脚本
├── yichong.db               # SQLite数据库文件
├── config.py                 # 配置文件（可选）
└── logs/                    # 日志目录（运行时创建）
```

### 2.1 文件职责说明

| 文件 | 职责 | 状态 |
|-----|-----|-----|
| `app.py` | 主应用入口，API路由定义 | 核心 |
| `models.py` | 数据库ORM模型定义 | 核心 |
| `index.html` | 前端页面，包含所有UI和交互逻辑 | 核心 |
| `requirements.txt` | Python依赖包列表 | 配置 |
| `test_api.py` | API接口测试脚本 | 测试 |

---

## 3. 数据库设计

### 3.1 实体关系图

```mermaid
erDiagram
    USER ||--o{ PET : owns
    PET ||--o{ PET_HEALTH : has
    PET ||--o{ CHRONIC_DISEASE : suffers
    PET ||--o{ HEALTH_REPORT : generates
    PET ||--o{ AI_HEALTH_ANALYSIS : analyzed_by
    USER ||--o{ REMINDER : sets
    USER ||--o{ POST : creates
    USER ||--o{ COMMENT : writes
    POST ||--o{ COMMENT : has
    USER ||--o{ HOSPICE_ORDER : orders
    USER ||--o{ CONSULTATION : requests
    USER ||--o{ MEMBER_SUBSCRIPTION : subscribes
```

### 3.2 核心表结构

#### 3.2.1 users（用户表）

| 字段名 | 类型 | 约束 | 说明 |
|-------|-----|-----|-----|
| id | INTEGER | PRIMARY KEY | 用户ID |
| openid | VARCHAR(100) | UNIQUE | 微信openid |
| nickname | VARCHAR(50) | | 用户昵称 |
| avatar | VARCHAR(200) | | 头像URL |
| phone | VARCHAR(20) | | 手机号 |
| member_level | VARCHAR(20) | DEFAULT 'normal' | 会员等级 |
| member_expire_at | DATETIME | | 会员到期时间 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

#### 3.2.2 pets（宠物表）

| 字段名 | 类型 | 约束 | 说明 |
|-------|-----|-----|-----|
| id | INTEGER | PRIMARY KEY | 宠物ID |
| user_id | INTEGER | FOREIGN KEY | 用户ID |
| name | VARCHAR(50) | NOT NULL | 宠物名称 |
| type | VARCHAR(20) | NOT NULL | 宠物类型（dog/cat） |
| breed | VARCHAR(50) | | 品种 |
| age | INTEGER | | 年龄 |
| weight | FLOAT | | 体重(kg) |
| gender | VARCHAR(10) | | 性别 |
| neutered | BOOLEAN | DEFAULT FALSE | 是否绝育 |
| avatar | VARCHAR(50) | | 头像emoji |
| is_elderly | BOOLEAN | DEFAULT FALSE | 是否老年宠物 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### 3.2.3 chronic_diseases（慢病记录表）

| 字段名 | 类型 | 约束 | 说明 |
|-------|-----|-----|-----|
| id | INTEGER | PRIMARY KEY | 记录ID |
| user_id | INTEGER | FOREIGN KEY | 用户ID |
| pet_id | INTEGER | FOREIGN KEY | 宠物ID |
| disease_type | VARCHAR(50) | NOT NULL | 疾病类型 |
| severity | VARCHAR(20) | | 严重程度 |
| diagnosis_date | DATETIME | | 确诊日期 |
| treatment_plan | TEXT | | 治疗方案 |
| medication | TEXT | | 用药情况 |
| symptoms | TEXT | | 症状描述 |
| last_check_date | DATETIME | | 上次检查日期 |
| next_check_date | DATETIME | | 下次复查日期 |
| status | VARCHAR(20) | DEFAULT 'active' | 状态 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### 3.2.4 ai_health_analysis（AI分析记录表）

| 字段名 | 类型 | 约束 | 说明 |
|-------|-----|-----|-----|
| id | INTEGER | PRIMARY KEY | 分析ID |
| user_id | INTEGER | FOREIGN KEY | 用户ID |
| pet_id | INTEGER | FOREIGN KEY | 宠物ID |
| analysis_type | VARCHAR(50) | | 分析类型 |
| input_data | TEXT | | 输入数据 |
| result | TEXT | | 分析结果 |
| confidence | FLOAT | | 置信度 |
| recommendations | TEXT | | 建议 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

---

## 4. API接口设计

### 4.1 接口总览

| 模块 | 接口数量 | 认证要求 |
|-----|---------|---------|
| 健康检查 | 1 | 无需 |
| 用户管理 | 3 | JWT |
| 宠物管理 | 5 | JWT |
| 慢病管理 | 5 | JWT |
| 健康报告 | 2 | JWT |
| AI诊断 | 1 | JWT |
| 营养推荐 | 3 | 部分JWT |
| 临终关怀 | 3 | JWT |
| 问诊服务 | 2 | JWT |
| 社区 | 6 | 部分JWT |
| 会员 | 2 | JWT |

### 4.2 接口详细设计

#### 4.2.1 用户认证接口

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/user/login` | POST | 用户登录/注册 |
| `/api/user/profile` | GET | 获取用户信息 |
| `/api/user/profile` | PUT | 更新用户信息 |

**POST /api/user/login**

请求体：
```json
{
    "openid": "string (微信openid)"
}
```

响应体：
```json
{
    "access_token": "string (JWT token)",
    "user": {
        "id": 1,
        "nickname": "string",
        "avatar": "string",
        "member_level": "string"
    }
}
```

#### 4.2.2 宠物管理接口

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/pets` | GET | 获取宠物列表 |
| `/api/pets` | POST | 添加宠物 |
| `/api/pets/{pet_id}` | GET | 获取宠物详情 |
| `/api/pets/{pet_id}` | PUT | 更新宠物信息 |
| `/api/pets/{pet_id}` | DELETE | 删除宠物 |

**POST /api/pets**

请求体：
```json
{
    "name": "string (必填)",
    "type": "string (dog/cat, 必填)",
    "breed": "string",
    "age": "integer",
    "weight": "float",
    "gender": "string (male/female)",
    "neutered": "boolean",
    "avatar": "string"
}
```

#### 4.2.3 慢病管理接口

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/chronic-diseases` | GET | 获取慢病记录 |
| `/api/chronic-diseases` | POST | 添加慢病记录 |
| `/api/chronic-diseases/{id}` | GET | 获取单条记录 |
| `/api/chronic-diseases/{id}` | PUT | 更新记录 |
| `/api/chronic-diseases/{id}` | DELETE | 删除记录 |

**POST /api/chronic-diseases**

请求体：
```json
{
    "pet_id": "integer (必填)",
    "disease_type": "string (heart/kidney/arthritis/diabetes/thyroid, 必填)",
    "severity": "string (mild/moderate/severe)",
    "diagnosis_date": "string (YYYY-MM-DD)",
    "treatment_plan": "string",
    "medication": "string",
    "symptoms": "string"
}
```

#### 4.2.4 AI诊断接口

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/ai/health-analysis` | POST | AI健康分析 |

**POST /api/ai/health-analysis**

请求体：
```json
{
    "pet_id": "integer (必填)",
    "analysis_type": "string (symptom_checker/health_risk/nutrition_analysis, 必填)",
    "symptoms": "array (症状列表，症状分析时必填)"
}
```

响应体：
```json
{
    "id": 1,
    "pet_id": 1,
    "analysis_type": "string",
    "result": "json string",
    "confidence": 0.92,
    "recommendations": "string",
    "created_at": "datetime"
}
```

#### 4.2.5 健康报告接口

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/health-reports` | GET | 获取报告列表 |
| `/api/health-reports/generate` | POST | 生成报告 |

#### 4.2.6 临终关怀接口

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/hospice/services` | GET | 获取服务列表 |
| `/api/hospice/orders` | GET | 获取订单列表 |
| `/api/hospice/orders` | POST | 创建订单 |

#### 4.2.7 公开接口（无需认证）

| API路径 | HTTP方法 | 功能描述 |
|--------|---------|---------|
| `/api/health` | GET | 健康检查 |
| `/api/doctors` | GET | 获取医生列表 |
| `/api/nutrition/foods` | GET | 获取食品列表 |
| `/api/posts` | GET | 获取帖子列表 |
| `/api/posts/{id}` | GET | 获取帖子详情 |
| `/api/posts/{id}/comments` | GET | 获取评论列表 |

---

## 5. 安全设计

### 5.1 认证机制

- **JWT Token**：使用Flask-JWT-Extended实现
- **Token有效期**：30天
- **Token存储**：前端localStorage存储

### 5.2 权限控制

| 接口类型 | 认证要求 |
|---------|---------|
| 公开数据接口 | 无需认证 |
| 用户数据接口 | 需JWT认证 |
| 敏感操作接口 | 需JWT认证 |

### 5.3 数据安全

- 密码不存储明文（本项目使用openid登录，无需密码）
- API请求参数验证
- 防止SQL注入（ORM自动处理）
- XSS防护（前端输入过滤）

---

## 6. 错误处理

### 6.1 统一错误响应格式

```json
{
    "error": "string (错误描述)",
    "code": "integer (错误码)"
}
```

### 6.2 错误码定义

| 错误码 | 含义 |
|-------|-----|
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 权限不足 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

---

**文档版本**：v1.0  
**创建日期**：2025年3月  
**适用项目**：颐宠·老年宠物颐养管家