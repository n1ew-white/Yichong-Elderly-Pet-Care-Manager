from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    openid = db.Column(db.String(128), unique=True, nullable=False)
    nickname = db.Column(db.String(64))
    avatar = db.Column(db.String(256))
    phone = db.Column(db.String(20))
    member_level = db.Column(db.String(20), default='normal')  # normal, vip, premium
    member_expire_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    pets = db.relationship('Pet', backref='owner', lazy='dynamic', cascade='all, delete-orphan')
    reminders = db.relationship('Reminder', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    posts = db.relationship('Post', backref='author', lazy='dynamic', cascade='all, delete-orphan')
    chronic_records = db.relationship('ChronicDisease', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    nutrition_plans = db.relationship('NutritionPlan', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    hospice_orders = db.relationship('HospiceOrder', backref='user', lazy='dynamic', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'nickname': self.nickname,
            'avatar': self.avatar,
            'phone': self.phone,
            'member_level': self.member_level,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Pet(db.Model):
    __tablename__ = 'pets'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(64), nullable=False)
    type = db.Column(db.String(20), nullable=False)  # dog, cat, other
    breed = db.Column(db.String(64))
    age = db.Column(db.Integer, nullable=False)
    weight = db.Column(db.Float)
    gender = db.Column(db.String(10))  # male, female
    neutered = db.Column(db.Boolean, default=False)
    avatar = db.Column(db.String(256))
    is_elderly = db.Column(db.Boolean, default=False)
    estimated_lifespan = db.Column(db.Integer)  # 预计寿命（月）
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    health_record = db.relationship('PetHealth', backref='pet', uselist=False, cascade='all, delete-orphan')
    reminders = db.relationship('Reminder', backref='pet', lazy='dynamic', cascade='all, delete-orphan')
    chronic_diseases = db.relationship('ChronicDisease', backref='pet', lazy='dynamic', cascade='all, delete-orphan')
    nutrition_plans = db.relationship('NutritionPlan', backref='pet', lazy='dynamic', cascade='all, delete-orphan')
    health_reports = db.relationship('HealthReport', backref='pet', lazy='dynamic', cascade='all, delete-orphan')

    def check_elderly(self):
        if self.type == 'dog' and self.age >= 7:
            self.is_elderly = True
        elif self.type == 'cat' and self.age >= 11:
            self.is_elderly = True
        elif self.type in ['other'] and self.age >= 5:
            self.is_elderly = True
        return self.is_elderly

    def calculate_health_score(self):
        score = 100
        if self.health_record:
            if 'heart_disease' in str(self.health_record.disease_history):
                score -= 15
            if 'kidney_disease' in str(self.health_record.disease_history):
                score -= 20
            if 'arthritis' in str(self.health_record.disease_history):
                score -= 10
            if 'diabetes' in str(self.health_record.disease_history):
                score -= 15
            if 'thyroid' in str(self.health_record.disease_history):
                score -= 10
        return max(0, score)

    def get_life_stage(self):
        if self.type == 'dog':
            if self.age < 2:
                return '幼年期'
            elif self.age < 7:
                return '壮年期'
            elif self.age < 10:
                return '中老年期'
            else:
                return '高龄期'
        elif self.type == 'cat':
            if self.age < 2:
                return '幼年期'
            elif self.age < 7:
                return '壮年期'
            elif self.age < 11:
                return '中老年期'
            else:
                return '高龄期'
        return '成年期'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'type': self.type,
            'breed': self.breed,
            'age': self.age,
            'weight': self.weight,
            'gender': self.gender,
            'neutered': self.neutered,
            'avatar': self.avatar,
            'is_elderly': self.check_elderly(),
            'health_score': self.calculate_health_score(),
            'life_stage': self.get_life_stage(),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class PetHealth(db.Model):
    __tablename__ = 'pet_health'

    id = db.Column(db.Integer, primary_key=True)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False, unique=True)
    disease_history = db.Column(db.Text)
    allergies = db.Column(db.Text)
    weight_records = db.Column(db.Text)
    health_scores = db.Column(db.Text)
    heart_rate = db.Column(db.Integer)
    blood_pressure = db.Column(db.String(20))
    kidney_function = db.Column(db.String(20))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'pet_id': self.pet_id,
            'disease_history': self.disease_history,
            'allergies': self.allergies,
            'weight_records': self.weight_records,
            'health_scores': self.health_scores,
            'heart_rate': self.heart_rate,
            'blood_pressure': self.blood_pressure,
            'kidney_function': self.kidney_function,
            'notes': self.notes,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


class ChronicDisease(db.Model):
    __tablename__ = 'chronic_diseases'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    disease_type = db.Column(db.String(50), nullable=False)  # heart, kidney, arthritis, diabetes, thyroid
    severity = db.Column(db.String(20))  # mild, moderate, severe
    diagnosis_date = db.Column(db.DateTime)
    treatment_plan = db.Column(db.Text)
    medication = db.Column(db.Text)
    symptoms = db.Column(db.Text)
    last_check_date = db.Column(db.DateTime)
    next_check_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='active')  # active, controlled, resolved
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        disease_names = {
            'heart': '心脏病',
            'kidney': '肾病',
            'arthritis': '关节炎',
            'diabetes': '糖尿病',
            'thyroid': '甲状腺疾病'
        }
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'disease_type': self.disease_type,
            'disease_name': disease_names.get(self.disease_type, self.disease_type),
            'severity': self.severity,
            'severity_text': {'mild': '轻度', 'moderate': '中度', 'severe': '重度'}.get(self.severity, self.severity),
            'diagnosis_date': self.diagnosis_date.isoformat() if self.diagnosis_date else None,
            'treatment_plan': self.treatment_plan,
            'medication': self.medication,
            'symptoms': self.symptoms,
            'last_check_date': self.last_check_date.isoformat() if self.last_check_date else None,
            'next_check_date': self.next_check_date.isoformat() if self.next_check_date else None,
            'status': self.status,
            'status_text': {'active': '治疗中', 'controlled': '已控制', 'resolved': '已康复'}.get(self.status, self.status),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class HealthIndicator(db.Model):
    __tablename__ = 'health_indicators'

    id = db.Column(db.Integer, primary_key=True)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    indicator_type = db.Column(db.String(50), nullable=False)  # weight, heart_rate, blood_pressure, glucose, creatinine
    value = db.Column(db.Float)
    unit = db.Column(db.String(20))
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)

    def to_dict(self):
        indicator_names = {
            'weight': '体重',
            'heart_rate': '心率',
            'blood_pressure': '血压',
            'glucose': '血糖',
            'creatinine': '肌酐',
            'bun': '尿素氮',
            'albumin': '白蛋白',
            'urine_protein': '尿蛋白'
        }
        return {
            'id': self.id,
            'pet_id': self.pet_id,
            'indicator_type': self.indicator_type,
            'indicator_name': indicator_names.get(self.indicator_type, self.indicator_type),
            'value': self.value,
            'unit': self.unit,
            'recorded_at': self.recorded_at.isoformat() if self.recorded_at else None,
            'notes': self.notes
        }


class HealthReport(db.Model):
    __tablename__ = 'health_reports'

    id = db.Column(db.Integer, primary_key=True)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    report_type = db.Column(db.String(50), nullable=False)  # monthly, quarterly, annual, special
    report_data = db.Column(db.Text)  # JSON
    health_score = db.Column(db.Integer)
    summary = db.Column(db.Text)
    recommendations = db.Column(db.Text)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'report_type': self.report_type,
            'report_type_text': {'monthly': '月度报告', 'quarterly': '季度报告', 'annual': '年度报告', 'special': '专项报告'}.get(self.report_type, self.report_type),
            'health_score': self.health_score,
            'summary': self.summary,
            'recommendations': self.recommendations,
            'generated_at': self.generated_at.isoformat() if self.generated_at else None
        }


class NutritionPlan(db.Model):
    __tablename__ = 'nutrition_plans'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    plan_name = db.Column(db.String(128))
    calories_target = db.Column(db.Float)
    protein_ratio = db.Column(db.Float)
    fat_ratio = db.Column(db.Float)
    carb_ratio = db.Column(db.Float)
    special_requirements = db.Column(db.Text)
    recommended_foods = db.Column(db.Text)
    feeding_schedule = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'plan_name': self.plan_name,
            'calories_target': self.calories_target,
            'protein_ratio': self.protein_ratio,
            'fat_ratio': self.fat_ratio,
            'carb_ratio': self.carb_ratio,
            'special_requirements': self.special_requirements,
            'recommended_foods': self.recommended_foods,
            'feeding_schedule': self.feeding_schedule,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class NutritionFood(db.Model):
    __tablename__ = 'nutrition_foods'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    brand = db.Column(db.String(64))
    food_type = db.Column(db.String(30))  # dry, wet, raw, supplement
    target_pet_type = db.Column(db.String(20))  # dog, cat, all
    target_age = db.Column(db.String(20))  # puppy, adult, senior, all
    calories_per_100g = db.Column(db.Float)
    protein_content = db.Column(db.Float)
    fat_content = db.Column(db.Float)
    carb_content = db.Column(db.Float)
    special_features = db.Column(db.Text)  # kidney_friendly, joint_support, weight_control
    price = db.Column(db.Float)
    rating = db.Column(db.Float, default=0)
    review_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'brand': self.brand,
            'food_type': self.food_type,
            'food_type_text': {'dry': '干粮', 'wet': '湿粮', 'raw': '生食', 'supplement': '营养品'}.get(self.food_type, self.food_type),
            'target_pet_type': self.target_pet_type,
            'target_age': self.target_age,
            'target_age_text': {'puppy': '幼犬/幼猫', 'adult': '成犬/成猫', 'senior': '老年犬/猫', 'all': '全年龄段'}.get(self.target_age, self.target_age),
            'calories_per_100g': self.calories_per_100g,
            'protein_content': self.protein_content,
            'fat_content': self.fat_content,
            'carb_content': self.carb_content,
            'special_features': self.special_features,
            'price': self.price,
            'rating': self.rating,
            'review_count': self.review_count
        }


class HospiceOrder(db.Model):
    __tablename__ = 'hospice_orders'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    service_type = db.Column(db.String(50), nullable=False)  # home_care, pain_management, end_of_life, memorial
    status = db.Column(db.String(20), default='pending')  # pending, confirmed, in_progress, completed, cancelled
    scheduled_date = db.Column(db.DateTime)
    address = db.Column(db.Text)
    phone = db.Column(db.String(20))
    pet_condition = db.Column(db.Text)
    special_requests = db.Column(db.Text)
    total_amount = db.Column(db.Float)
    payment_status = db.Column(db.String(20), default='unpaid')  # unpaid, paid, refunded
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        service_names = {
            'home_care': '居家照护',
            'pain_management': '疼痛管理',
            'end_of_life': '临终关怀',
            'memorial': '告别仪式',
            'memorial_diamond': '纪念钻石',
            'ashes_scattering': '骨灰撒放'
        }
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'service_type': self.service_type,
            'service_name': service_names.get(self.service_type, self.service_type),
            'status': self.status,
            'status_text': {'pending': '待确认', 'confirmed': '已确认', 'in_progress': '进行中', 'completed': '已完成', 'cancelled': '已取消'}.get(self.status, self.status),
            'scheduled_date': self.scheduled_date.isoformat() if self.scheduled_date else None,
            'address': self.address,
            'phone': self.phone,
            'pet_condition': self.pet_condition,
            'special_requests': self.special_requests,
            'total_amount': self.total_amount,
            'payment_status': self.payment_status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class HospiceService(db.Model):
    __tablename__ = 'hospice_services'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text)
    base_price = db.Column(db.Float)
    duration = db.Column(db.Integer)  # minutes
    features = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'base_price': self.base_price,
            'duration': self.duration,
            'features': self.features
        }


class AIHealthAnalysis(db.Model):
    __tablename__ = 'ai_health_analyses'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    analysis_type = db.Column(db.String(50), nullable=False)  # symptom_checker, health_risk, nutrition_analysis
    input_data = db.Column(db.Text)  # JSON
    result = db.Column(db.Text)  # JSON
    confidence = db.Column(db.Float)
    recommendations = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'analysis_type': self.analysis_type,
            'analysis_type_text': {'symptom_checker': '症状分析', 'health_risk': '健康风险评估', 'nutrition_analysis': '营养分析'}.get(self.analysis_type, self.analysis_type),
            'confidence': self.confidence,
            'recommendations': self.recommendations,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Reminder(db.Model):
    __tablename__ = 'reminders'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    title = db.Column(db.String(128), nullable=False)
    content = db.Column(db.Text)
    type = db.Column(db.String(20), nullable=False)  # medicine, checkup, vaccine, nutrition, exercise
    remind_time = db.Column(db.Time, nullable=False)
    repeat_type = db.Column(db.String(20), default='once')  # once, daily, weekly, monthly
    dosage = db.Column(db.String(64))
    is_completed = db.Column(db.Boolean, default=False)
    completed_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'title': self.title,
            'content': self.content,
            'type': self.type,
            'type_text': {'medicine': '用药', 'checkup': '体检', 'vaccine': '疫苗', 'nutrition': '营养', 'exercise': '运动'}.get(self.type, self.type),
            'remind_time': self.remind_time.strftime('%H:%M') if self.remind_time else None,
            'repeat_type': self.repeat_type,
            'repeat_type_text': {'once': '一次', 'daily': '每天', 'weekly': '每周', 'monthly': '每月'}.get(self.repeat_type, self.repeat_type),
            'dosage': self.dosage,
            'is_completed': self.is_completed,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Post(db.Model):
    __tablename__ = 'posts'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'))
    content = db.Column(db.Text, nullable=False)
    images = db.Column(db.Text)
    tags = db.Column(db.Text)
    likes_count = db.Column(db.Integer, default=0)
    comments_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    comments = db.relationship('Comment', backref='post', lazy='dynamic', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'author': self.author.nickname if self.author else '匿名用户',
            'author_avatar': self.author.avatar if self.author else None,
            'pet_id': self.pet_id,
            'content': self.content,
            'images': self.images,
            'tags': self.tags,
            'likes_count': self.likes_count,
            'comments_count': self.comments_count,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Comment(db.Model):
    __tablename__ = 'comments'

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    author = db.relationship('User', backref='comments')

    def to_dict(self):
        return {
            'id': self.id,
            'post_id': self.post_id,
            'user_id': self.user_id,
            'author': self.author.nickname if self.author else '匿名用户',
            'author_avatar': self.author.avatar if self.author else None,
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Like(db.Model):
    __tablename__ = 'likes'

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (db.UniqueConstraint('post_id', 'user_id', name='unique_like'),)


class Doctor(db.Model):
    __tablename__ = 'doctors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    avatar = db.Column(db.String(256))
    title = db.Column(db.String(128))
    specialty = db.Column(db.String(128))
    experience = db.Column(db.Integer)
    rating = db.Column(db.Float, default=5.0)
    consultation_count = db.Column(db.Integer, default=0)
    fee = db.Column(db.Float, default=29.9)
    introduction = db.Column(db.Text)
    available_services = db.Column(db.Text)  # JSON
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    consultations = db.relationship('Consultation', backref='doctor', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'avatar': self.avatar,
            'title': self.title,
            'specialty': self.specialty,
            'experience': self.experience,
            'rating': self.rating,
            'consultation_count': self.consultation_count,
            'fee': self.fee,
            'introduction': self.introduction,
            'available_services': self.available_services
        }


class Consultation(db.Model):
    __tablename__ = 'consultations'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    type = db.Column(db.String(20), default='text')
    status = db.Column(db.String(20), default='pending')
    description = db.Column(db.Text)
    images = db.Column(db.Text)
    fee = db.Column(db.Float, default=29.9)
    doctor_response = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = db.relationship('User', backref='consultations')
    pet = db.relationship('Pet', backref='consultations')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'pet_id': self.pet_id,
            'pet_name': self.pet.name if self.pet else None,
            'doctor_id': self.doctor_id,
            'doctor_name': self.doctor.name if self.doctor else None,
            'type': self.type,
            'type_text': {'text': '图文问诊', 'phone': '电话问诊', 'video': '视频问诊'}.get(self.type, self.type),
            'status': self.status,
            'status_text': {'pending': '待接诊', 'ongoing': '问诊中', 'completed': '已完成', 'cancelled': '已取消'}.get(self.status, self.status),
            'description': self.description,
            'doctor_response': self.doctor_response,
            'fee': self.fee,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


class MemberSubscription(db.Model):
    __tablename__ = 'member_subscriptions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    plan_type = db.Column(db.String(20), nullable=False)  # monthly, quarterly, yearly
    start_date = db.Column(db.DateTime, default=datetime.utcnow)
    end_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='active')  # active, expired, cancelled
    amount = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'plan_type': self.plan_type,
            'plan_type_text': {'monthly': '月度会员', 'quarterly': '季度会员', 'yearly': '年度会员'}.get(self.plan_type, self.plan_type),
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'status': self.status,
            'amount': self.amount,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
