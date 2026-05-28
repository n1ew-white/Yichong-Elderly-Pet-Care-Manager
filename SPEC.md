#颐宠 - 老年宠物颐养管家 技术规格说明

## 1. 项目概述
- **项目名称**: 颐宠 (YiChong)
- **项目类型**: 微信小程序 + Web应用
- **核心功能**: 专注7岁以上老年宠物健康管理的综合服务平台
- **目标用户**: 26-40岁女性，养宠5年以上的资深宠主

## 2. 技术架构

### 2.1 前端技术栈
- **微信小程序**: 原生开发 + Vant Weapp UI组件库
- **Web端**: HTML5 + CSS3 + JavaScript (Vue.js)
- **移动端适配**: 响应式设计，最大宽度750px
- **UI框架**: Vant Weapp / ColorUI
- **图标**: Emoji + 自定义图标

### 2.2 后端技术栈
- **框架**: Python Flask
- **数据库**: SQLite (开发) / PostgreSQL (生产)
- **ORM**: SQLAlchemy
- **API**: RESTful API
- **认证**: JWT Token

### 2.3 云服务
- **微信云开发**: 用户认证、支付、消息推送
- **云数据库**: 宠物档案、健康数据存储
- **CDN**: 静态资源加速

## 3. 功能模块设计

### 3.1 用户模块
- 微信一键登录
- 用户信息管理
- 宠物列表管理（支持多宠物）

### 3.2 宠物档案模块
- 基础信息（昵称、品种、年龄、体重）
- 健康档案（病史、过敏原、体检记录）
- 宠物头像上传
- 老年宠物标识

### 3.3 健康管理模块
- 用药提醒（自定义时间、频率）
- 体检提醒（年度疫苗、体检）
- 复诊提醒（慢性病随访）
- 健康数据记录（体重、血压等）

### 3.4 慢病管理模块
- 常见老年病追踪
  - 心脏病
  - 慢性肾病
  - 关节炎
  - 糖尿病
  - 甲状腺疾病
- 症状记录与分析
- 饮食调整建议

### 3.5 在线问诊模块
- 兽医专家匹配
- 图文问诊
- 电话问诊
- 处方开具
- 用药指导

### 3.6 社区交流模块
- 动态发布（图文）
- 评论点赞
- 话题标签
- 用户关注
- 问答互助

### 3.7 服务预约模块
- 体检预约
- 康复理疗
- 营养咨询
- 临终关怀

## 4. 数据模型

### 4.1 User (用户)
```
- id: INTEGER PRIMARY KEY
- openid: VARCHAR(128) UNIQUE
- nickname: VARCHAR(64)
- avatar: VARCHAR(256)
- phone: VARCHAR(20)
- created_at: DATETIME
- updated_at: DATETIME
```

### 4.2 Pet (宠物)
```
- id: INTEGER PRIMARY KEY
- user_id: INTEGER FK
- name: VARCHAR(64)
- type: ENUM('dog', 'cat', 'other')
- breed: VARCHAR(64)
- age: INTEGER
- weight: DECIMAL(5,2)
- gender: ENUM('male', 'female')
- neutered: BOOLEAN
- avatar: VARCHAR(256)
- is_elderly: BOOLEAN
- created_at: DATETIME
- updated_at: DATETIME
```

### 4.3 PetHealth (宠物健康档案)
```
- id: INTEGER PRIMARY KEY
- pet_id: INTEGER FK
- disease_history: TEXT
- allergies: TEXT
- weight_records: JSON
- health_scores: JSON
- created_at: DATETIME
- updated_at: DATETIME
```

### 4.4 Reminder (提醒)
```
- id: INTEGER PRIMARY KEY
- user_id: INTEGER FK
- pet_id: INTEGER FK
- title: VARCHAR(128)
- content: TEXT
- type: ENUM('medicine', 'checkup', 'vaccine', 'other')
- remind_time: TIME
- repeat_type: ENUM('once', 'daily', 'weekly', 'monthly')
- is_completed: BOOLEAN
- created_at: DATETIME
```

### 4.5 Post (社区帖子)
```
- id: INTEGER PRIMARY KEY
- user_id: INTEGER FK
- pet_id: INTEGER FK (optional)
- content: TEXT
- images: JSON
- tags: JSON
- likes_count: INTEGER
- comments_count: INTEGER
- created_at: DATETIME
```

### 4.6 Consultation (问诊)
```
- id: INTEGER PRIMARY KEY
- user_id: INTEGER FK
- pet_id: INTEGER FK
- doctor_id: INTEGER FK
- type: ENUM('text', 'phone', 'video')
- status: ENUM('pending', 'ongoing', 'completed', 'cancelled')
- description: TEXT
- images: JSON
- fee: DECIMAL(10,2)
- created_at: DATETIME
```

## 5. API接口设计

### 5.1 用户相关
- `POST /api/user/login` - 微信登录
- `GET /api/user/profile` - 获取用户信息
- `PUT /api/user/profile` - 更新用户信息

### 5.2 宠物相关
- `GET /api/pets` - 获取宠物列表
- `POST /api/pets` - 添加宠物
- `GET /api/pets/<id>` - 获取宠物详情
- `PUT /api/pets/<id>` - 更新宠物信息
- `DELETE /api/pets/<id>` - 删除宠物
- `GET /api/pets/<id>/health` - 获取健康档案
- `PUT /api/pets/<id>/health` - 更新健康档案

### 5.3 提醒相关
- `GET /api/reminders` - 获取提醒列表
- `POST /api/reminders` - 创建提醒
- `PUT /api/reminders/<id>` - 更新提醒
- `PUT /api/reminders/<id>/complete` - 完成提醒
- `DELETE /api/reminders/<id>` - 删除提醒

### 5.4 社区相关
- `GET /api/posts` - 获取帖子列表
- `POST /api/posts` - 发布帖子
- `GET /api/posts/<id>` - 获取帖子详情
- `POST /api/posts/<id>/like` - 点赞
- `POST /api/posts/<id>/comment` - 评论

### 5.5 问诊相关
- `GET /api/doctors` - 获取医生列表
- `POST /api/consultations` - 创建问诊
- `GET /api/consultations/<id>` - 获取问诊详情
- `PUT /api/consultations/<id>` - 更新问诊状态

## 6. 页面结构

### 6.1 微信小程序页面
```
pages/
├── index/              # 首页
├── pet-list/           # 宠物列表
├── pet-detail/         # 宠物详情
├── pet-add/            # 添加宠物
├── health-record/      # 健康档案
├── reminder/           # 用药提醒
├── reminder-add/       # 添加提醒
├── community/          # 社区首页
├── post-detail/        # 帖子详情
├── post-publish/       # 发布帖子
├── consultation/       # 在线问诊
├── consultation-chat/  # 问诊聊天
├── service/            # 服务列表
├── profile/            # 个人中心
└── settings/           # 设置
```

### 6.2 Web端页面
- `/` - 首页（宠物列表+健康概览）
- `/health` - 健康档案
- `/reminder` - 用药提醒
- `/community` - 社区交流
- `/service` - 服务预约
- `/profile` - 个人中心

## 7. 核心算法

### 7.1 老年宠物判定
```python
def is_elderly_pet(pet_type, age):
    if pet_type == 'dog':
        return age >= 7
    elif pet_type == 'cat':
        return age >= 11
    return age >= 5
```

### 7.2 健康评分算法
```python
def calculate_health_score(pet):
    score = 100
    if pet.heart_disease:
        score -= 15
    if pet.kidney_disease:
        score -= 20
    if pet.arthritis:
        score -= 10
    if pet.dental_issues:
        score -= 5
    return max(0, score)
```

### 7.3 提醒推送时间
```python
def get_next_reminder_time(reminder):
    if reminder.repeat_type == 'daily':
        return datetime.now().replace(hour=reminder.remind_time.hour)
    elif reminder.repeat_type == 'weekly':
        return get_next_weekday(reminder.remind_time)
    return reminder.remind_time
```

## 8. 性能优化

### 8.1 前端优化
- 图片懒加载
- 列表虚拟滚动
- 请求缓存
- 骨架屏加载

### 8.2 后端优化
- 数据库索引优化
- Redis缓存热点数据
- 分页查询
- 异步任务队列

## 9. 安全措施

### 9.1 认证授权
- JWT Token认证
- 微信OAuth2.0登录
- 敏感数据加密存储

### 9.2 数据安全
- HTTPS传输
- SQL注入防护
- XSS防护
- CSRF Token

## 10. 扩展功能规划

### v2.0 (慢病管理)
- 智能健康报告生成
- 饮食推荐引擎
- 运动康复计划

### v3.0 (临终关怀)
- 临终照护指导
- 告别仪式预约
- 纪念品定制

### v4.0 (AI智能化)
- AI健康诊断
- 智能客服
- 个性化推荐

## 11. 部署架构

### 开发环境
- Python 3.9+
- Flask Development Server
- SQLite Database

### 生产环境
- Python 3.9+
- Nginx + Gunicorn
- PostgreSQL
- Redis Cache
- 微信云开发

## 12. 项目文件结构
```
a-project/
├── README.md
├── SPEC.md
├── index.html
├── app.py                 # Flask后端主文件
├── requirements.txt
├── models.py               # 数据模型
├── static/
│   └── css/
│       └── common.css
└── templates/
    └── (可选的其他HTML模板)
```
