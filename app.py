import os
from datetime import timedelta, datetime
from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from models import db, User, Pet, PetHealth, Reminder, Post, Comment, Like, Doctor, Consultation, ChronicDisease, HealthIndicator, HealthReport, NutritionPlan, NutritionFood, HospiceOrder, HospiceService, AIHealthAnalysis, MemberSubscription
import json

app = Flask(__name__, static_folder='static')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'yichong-secret-key-2025')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///yichong.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key-yichong')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)

CORS(app)
db.init_app(app)
jwt = JWTManager(app)


def init_db():
    with app.app_context():
        db.drop_all()
        db.create_all()

        if Doctor.query.count() == 0:
            doctors = [
                Doctor(
                    name='王医生',
                    title='资深宠物内科专家',
                    specialty='老年宠物心血管疾病、肾脏疾病',
                    experience=15,
                    rating=4.9,
                    consultation_count=1234,
                    fee=29.9,
                    introduction='从事宠物医疗15年，擅长老年宠物慢性病管理，尤其在心脏病和肾病领域有丰富经验。',
                    available_services=json.dumps(['图文问诊', '电话问诊', '慢病管理'])
                ),
                Doctor(
                    name='李医生',
                    title='宠物营养师',
                    specialty='宠物营养调理、处方粮指导',
                    experience=10,
                    rating=4.8,
                    consultation_count=856,
                    fee=19.9,
                    introduction='国家认证宠物营养师，专注于宠物营养健康，为老年宠物制定个性化饮食方案。',
                    available_services=json.dumps(['营养咨询', '饮食方案', '体重管理'])
                ),
                Doctor(
                    name='张医生',
                    title='宠物骨科专家',
                    specialty='宠物骨科、关节康复',
                    experience=12,
                    rating=4.9,
                    consultation_count=968,
                    fee=39.9,
                    introduction='宠物骨科专家，擅长老年宠物关节疾病治疗和康复理疗。',
                    available_services=json.dumps(['关节护理', '康复训练', '疼痛管理'])
                ),
                Doctor(
                    name='陈医生',
                    title='宠物内分泌专家',
                    specialty='糖尿病、甲状腺疾病',
                    experience=8,
                    rating=4.7,
                    consultation_count=654,
                    fee=29.9,
                    introduction='专注于宠物内分泌疾病诊治，在糖尿病和甲状腺疾病管理方面有丰富经验。',
                    available_services=json.dumps(['糖尿病管理', '甲状腺调理'])
                )
            ]
            for doctor in doctors:
                db.session.add(doctor)
            db.session.commit()

        if User.query.count() == 0:
            test_user = User(
                openid='test_openid_001',
                nickname='宠物家长',
                avatar='👤',
                member_level='vip',
                member_expire_at=datetime(2027, 12, 31)
            )
            db.session.add(test_user)
            db.session.commit()

            test_pet1 = Pet(
                user_id=test_user.id,
                name='豆豆',
                type='dog',
                breed='泰迪',
                age=9,
                weight=8.5,
                gender='male',
                neutered=True,
                avatar='🐕',
                is_elderly=True
            )
            test_pet2 = Pet(
                user_id=test_user.id,
                name='咪咪',
                type='cat',
                breed='英短',
                age=11,
                weight=4.2,
                gender='female',
                neutered=True,
                avatar='🐱',
                is_elderly=True
            )
            db.session.add(test_pet1)
            db.session.add(test_pet2)
            db.session.commit()

            health1 = PetHealth(
                pet_id=test_pet1.id,
                disease_history='心脏二级杂音,关节退化',
                allergies='鸡肉,海鲜',
                weight_records=json.dumps([{'date': '2025-01', 'weight': 8.5}, {'date': '2025-03', 'weight': 8.3}]),
                heart_rate=85,
                blood_pressure='120/80',
                kidney_function='正常'
            )
            health2 = PetHealth(
                pet_id=test_pet2.id,
                disease_history='慢性肾病二期,牙齿问题,甲状腺亢进（已控制）',
                allergies='',
                weight_records=json.dumps([{'date': '2025-01', 'weight': 4.3}, {'date': '2025-03', 'weight': 4.2}]),
                kidney_function='二级'
            )
            db.session.add(health1)
            db.session.add(health2)
            db.session.commit()

            chronic1 = ChronicDisease(
                user_id=test_user.id,
                pet_id=test_pet1.id,
                disease_type='heart',
                severity='mild',
                diagnosis_date=datetime(2024, 6, 15),
                treatment_plan='每日服用辅酶Q10，定期复查心脏功能',
                medication='辅酶Q10 1粒/日',
                symptoms='偶尔咳嗽，运动后喘息',
                last_check_date=datetime(2025, 3, 1),
                next_check_date=datetime(2025, 6, 1),
                status='controlled'
            )
            chronic2 = ChronicDisease(
                user_id=test_user.id,
                pet_id=test_pet1.id,
                disease_type='arthritis',
                severity='moderate',
                diagnosis_date=datetime(2024, 3, 10),
                treatment_plan='每日补充软骨素，定期游泳康复训练',
                medication='软骨素 2粒/日',
                symptoms='走路跛行，上下楼梯困难',
                last_check_date=datetime(2025, 2, 15),
                next_check_date=datetime(2025, 5, 15),
                status='active'
            )
            chronic3 = ChronicDisease(
                user_id=test_user.id,
                pet_id=test_pet2.id,
                disease_type='kidney',
                severity='moderate',
                diagnosis_date=datetime(2023, 12, 1),
                treatment_plan='低磷处方粮，每日监测饮水量',
                medication='肾康粉 1袋/日',
                symptoms='多饮多尿，体重下降',
                last_check_date=datetime(2025, 3, 10),
                next_check_date=datetime(2025, 4, 10),
                status='active'
            )
            db.session.add(chronic1)
            db.session.add(chronic2)
            db.session.add(chronic3)
            db.session.commit()

            from datetime import time
            reminders = [
                Reminder(
                    user_id=test_user.id,
                    pet_id=test_pet1.id,
                    title='辅酶Q10 - 保护心脏',
                    content='每日一次，随餐服用',
                    type='medicine',
                    remind_time=time(8, 0),
                    repeat_type='daily',
                    dosage='1粒'
                ),
                Reminder(
                    user_id=test_user.id,
                    pet_id=test_pet1.id,
                    title='软骨素 - 关节保健',
                    content='每日一次',
                    type='medicine',
                    remind_time=time(8, 0),
                    repeat_type='daily',
                    dosage='2粒'
                ),
                Reminder(
                    user_id=test_user.id,
                    pet_id=test_pet2.id,
                    title='肾处方粮罐头',
                    content='慢性肾病处方粮，每日3次',
                    type='nutrition',
                    remind_time=time(9, 0),
                    repeat_type='daily',
                    dosage='1/3罐'
                ),
                Reminder(
                    user_id=test_user.id,
                    pet_id=test_pet2.id,
                    title='血压监测',
                    content='每周监测血压变化',
                    type='checkup',
                    remind_time=time(10, 0),
                    repeat_type='weekly'
                )
            ]
            for reminder in reminders:
                db.session.add(reminder)
            db.session.commit()

            posts = [
                Post(
                    user_id=test_user.id,
                    pet_id=test_pet1.id,
                    content='我家豆豆今年9岁了，心脏一直不太好。最近在医生的建议下开始吃辅酶Q10，感觉精神状态好了很多。有同样情况的狗子家长可以一起交流一下~',
                    tags=json.dumps(['老年犬护理', '心脏健康', '辅酶Q10']),
                    likes_count=56,
                    comments_count=23
                ),
                Post(
                    user_id=test_user.id,
                    pet_id=test_pet2.id,
                    content='求推荐适合肾衰猫咪的处方粮，目前在吃皇家k/d，想换个口味试试。各位有什么好的建议吗？',
                    tags=json.dumps(['老年猫饮食', '慢性肾病', '处方粮']),
                    likes_count=28,
                    comments_count=45
                )
            ]
            for post in posts:
                db.session.add(post)
            db.session.commit()

            nutrition_plan = NutritionPlan(
                user_id=test_user.id,
                pet_id=test_pet1.id,
                plan_name='老年犬健康营养计划',
                calories_target=350,
                protein_ratio=28,
                fat_ratio=12,
                carb_ratio=50,
                special_requirements='低钠、高纤维',
                recommended_foods=json.dumps(['皇家老年犬粮', '希尔斯kd处方粮']),
                feeding_schedule=json.dumps([{'time': '08:00', 'amount': '150g'}, {'time': '18:00', 'amount': '150g'}])
            )
            db.session.add(nutrition_plan)
            db.session.commit()

            nutrition_foods = [
                NutritionFood(
                    name='皇家老年犬专用粮',
                    brand='皇家',
                    food_type='dry',
                    target_pet_type='dog',
                    target_age='senior',
                    calories_per_100g=320,
                    protein_content=26,
                    fat_content=12,
                    carb_content=52,
                    special_features=json.dumps(['关节支持', '心脏保护']),
                    price=189.0,
                    rating=4.8,
                    review_count=2341
                ),
                NutritionFood(
                    name='希尔斯k/d处方粮',
                    brand='希尔斯',
                    food_type='dry',
                    target_pet_type='cat',
                    target_age='senior',
                    calories_per_100g=290,
                    protein_content=18,
                    fat_content=10,
                    carb_content=62,
                    special_features=json.dumps(['肾脏友好', '低磷']),
                    price=258.0,
                    rating=4.9,
                    review_count=1876
                ),
                NutritionFood(
                    name='麦德氏软骨素',
                    brand='麦德氏',
                    food_type='supplement',
                    target_pet_type='dog',
                    target_age='senior',
                    price=128.0,
                    rating=4.7,
                    review_count=3456
                ),
                NutritionFood(
                    name='辅酶Q10胶囊',
                    brand='VetriScience',
                    food_type='supplement',
                    target_pet_type='all',
                    target_age='senior',
                    price=218.0,
                    rating=4.8,
                    review_count=1234
                )
            ]
            for food in nutrition_foods:
                db.session.add(food)
            db.session.commit()

            hospice_services = [
                HospiceService(
                    name='居家临终照护',
                    description='专业团队上门提供临终关怀服务，让宠物在熟悉的环境中安详离去',
                    base_price=1200.0,
                    duration=180,
                    features=json.dumps(['24小时陪护', '疼痛管理', '心理支持'])
                ),
                HospiceService(
                    name='疼痛管理咨询',
                    description='针对老年宠物慢性疼痛提供专业评估和管理方案',
                    base_price=299.0,
                    duration=60,
                    features=json.dumps(['疼痛评估', '药物指导', '康复建议'])
                ),
                HospiceService(
                    name='告别仪式',
                    description='为宠物举办温馨的告别仪式，留下珍贵回忆',
                    base_price=1800.0,
                    duration=120,
                    features=json.dumps(['告别仪式', '骨灰处理', '纪念品'])
                ),
                HospiceService(
                    name='纪念钻石',
                    description='将宠物骨灰制成钻石，永久珍藏',
                    base_price=3800.0,
                    features=json.dumps(['骨灰钻石', '定制证书', '精美礼盒'])
                )
            ]
            for service in hospice_services:
                db.session.add(service)
            db.session.commit()

            health_report = HealthReport(
                pet_id=test_pet1.id,
                report_type='monthly',
                report_data=json.dumps({'indicators': {'weight': 8.5, 'heart_rate': 85}}),
                health_score=82,
                summary='豆豆本月健康状况良好，心脏功能稳定，关节问题需要继续关注。',
                recommendations='1. 继续坚持每日服用辅酶Q10和软骨素\n2. 每周进行2-3次游泳康复训练\n3. 注意控制体重，避免过度肥胖\n4. 下月进行定期体检'
            )
            db.session.add(health_report)
            db.session.commit()


@app.route('/')
def index():
    return jsonify({
        'message': '欢迎使用颐宠 API',
        'version': '2.0.0',
        'description': '老年宠物颐养管家后端服务 - 完整功能版',
        'features': ['宠物档案', '慢病管理', '健康报告', 'AI诊断', '营养推荐', '临终关怀']
    })


@app.route('/api/health')
def health():
    return jsonify({'status': 'ok', 'version': '2.0.0'})


@app.route('/api/user/login', methods=['POST'])
def login():
    data = request.get_json()
    openid = data.get('openid', 'test_user_default')

    user = User.query.filter_by(openid=openid).first()
    if not user:
        user = User(openid=openid, nickname='新用户')
        db.session.add(user)
        db.session.commit()

    access_token = create_access_token(identity=user.id)
    return jsonify({
        'access_token': access_token,
        'user': user.to_dict()
    })


@app.route('/api/user/profile')
@jwt_required()
def get_profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': '用户不存在'}), 404
    return jsonify(user.to_dict())


@app.route('/api/user/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': '用户不存在'}), 404

    data = request.get_json()
    if 'nickname' in data:
        user.nickname = data['nickname']
    if 'avatar' in data:
        user.avatar = data['avatar']
    if 'phone' in data:
        user.phone = data['phone']

    db.session.commit()
    return jsonify(user.to_dict())


@app.route('/api/pets', methods=['GET'])
@jwt_required()
def get_pets():
    user_id = get_jwt_identity()
    pets = Pet.query.filter_by(user_id=user_id).all()
    return jsonify([pet.to_dict() for pet in pets])


@app.route('/api/pets', methods=['POST'])
@jwt_required()
def create_pet():
    user_id = get_jwt_identity()
    data = request.get_json()

    pet = Pet(
        user_id=user_id,
        name=data['name'],
        type=data['type'],
        breed=data.get('breed', ''),
        age=data['age'],
        weight=data.get('weight'),
        gender=data.get('gender'),
        neutered=data.get('neutered', False),
        avatar=data.get('avatar', '🐾')
    )
    pet.check_elderly()

    db.session.add(pet)
    db.session.commit()

    if 'disease_history' in data or 'allergies' in data:
        health = PetHealth(
            pet_id=pet.id,
            disease_history=data.get('disease_history', ''),
            allergies=data.get('allergies', '')
        )
        db.session.add(health)
        db.session.commit()

    return jsonify(pet.to_dict()), 201


@app.route('/api/pets/<int:pet_id>')
@jwt_required()
def get_pet(pet_id):
    user_id = get_jwt_identity()
    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404
    return jsonify(pet.to_dict())


@app.route('/api/pets/<int:pet_id>', methods=['PUT'])
@jwt_required()
def update_pet(pet_id):
    user_id = get_jwt_identity()
    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    data = request.get_json()
    if 'name' in data:
        pet.name = data['name']
    if 'breed' in data:
        pet.breed = data['breed']
    if 'age' in data:
        pet.age = data['age']
        pet.check_elderly()
    if 'weight' in data:
        pet.weight = data['weight']
    if 'avatar' in data:
        pet.avatar = data['avatar']

    db.session.commit()
    return jsonify(pet.to_dict())


@app.route('/api/pets/<int:pet_id>', methods=['DELETE'])
@jwt_required()
def delete_pet(pet_id):
    user_id = get_jwt_identity()
    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    db.session.delete(pet)
    db.session.commit()
    return jsonify({'message': '删除成功'}), 200


@app.route('/api/pets/<int:pet_id>/health')
@jwt_required()
def get_pet_health(pet_id):
    user_id = get_jwt_identity()
    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    health = PetHealth.query.filter_by(pet_id=pet_id).first()
    if not health:
        health = PetHealth(pet_id=pet_id)
        db.session.add(health)
        db.session.commit()

    return jsonify(health.to_dict())


@app.route('/api/pets/<int:pet_id>/health', methods=['PUT'])
@jwt_required()
def update_pet_health(pet_id):
    user_id = get_jwt_identity()
    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    health = PetHealth.query.filter_by(pet_id=pet_id).first()
    if not health:
        health = PetHealth(pet_id=pet_id)
        db.session.add(health)

    data = request.get_json()
    for key in ['disease_history', 'allergies', 'weight_records', 'heart_rate', 'blood_pressure', 'kidney_function', 'notes']:
        if key in data:
            setattr(health, key, data[key])

    db.session.commit()
    return jsonify(health.to_dict())


@app.route('/api/chronic-diseases', methods=['GET'])
@jwt_required()
def get_chronic_diseases():
    user_id = get_jwt_identity()
    diseases = ChronicDisease.query.filter_by(user_id=user_id).all()
    return jsonify([d.to_dict() for d in diseases])


@app.route('/api/chronic-diseases', methods=['POST'])
@jwt_required()
def create_chronic_disease():
    user_id = get_jwt_identity()
    data = request.get_json()

    disease = ChronicDisease(
        user_id=user_id,
        pet_id=data['pet_id'],
        disease_type=data['disease_type'],
        severity=data.get('severity', 'mild'),
        diagnosis_date=datetime.fromisoformat(data.get('diagnosis_date', datetime.utcnow().isoformat())),
        treatment_plan=data.get('treatment_plan', ''),
        medication=data.get('medication', ''),
        symptoms=data.get('symptoms', ''),
        status='active'
    )

    db.session.add(disease)
    db.session.commit()

    return jsonify(disease.to_dict()), 201


@app.route('/api/chronic-diseases/<int:disease_id>')
@jwt_required()
def get_chronic_disease(disease_id):
    user_id = get_jwt_identity()
    disease = ChronicDisease.query.filter_by(id=disease_id, user_id=user_id).first()
    if not disease:
        return jsonify({'error': '记录不存在'}), 404
    return jsonify(disease.to_dict())


@app.route('/api/chronic-diseases/<int:disease_id>', methods=['PUT'])
@jwt_required()
def update_chronic_disease(disease_id):
    user_id = get_jwt_identity()
    disease = ChronicDisease.query.filter_by(id=disease_id, user_id=user_id).first()
    if not disease:
        return jsonify({'error': '记录不存在'}), 404

    data = request.get_json()
    for key in ['severity', 'treatment_plan', 'medication', 'symptoms', 'last_check_date', 'next_check_date', 'status']:
        if key in data:
            setattr(disease, key, data[key])

    db.session.commit()
    return jsonify(disease.to_dict())


@app.route('/api/chronic-diseases/<int:disease_id>', methods=['DELETE'])
@jwt_required()
def delete_chronic_disease(disease_id):
    user_id = get_jwt_identity()
    disease = ChronicDisease.query.filter_by(id=disease_id, user_id=user_id).first()
    if not disease:
        return jsonify({'error': '记录不存在'}), 404

    db.session.delete(disease)
    db.session.commit()
    return jsonify({'message': '删除成功'}), 200


@app.route('/api/health-indicators', methods=['GET'])
@jwt_required()
def get_health_indicators():
    user_id = get_jwt_identity()
    pet_id = request.args.get('pet_id')
    if pet_id:
        indicators = HealthIndicator.query.filter_by(pet_id=pet_id).order_by(HealthIndicator.recorded_at.desc()).all()
    else:
        pets = Pet.query.filter_by(user_id=user_id).all()
        pet_ids = [p.id for p in pets]
        indicators = HealthIndicator.query.filter(HealthIndicator.pet_id.in_(pet_ids)).order_by(HealthIndicator.recorded_at.desc()).all()
    return jsonify([i.to_dict() for i in indicators])


@app.route('/api/health-indicators', methods=['POST'])
@jwt_required()
def create_health_indicator():
    user_id = get_jwt_identity()
    data = request.get_json()

    indicator = HealthIndicator(
        pet_id=data['pet_id'],
        indicator_type=data['indicator_type'],
        value=data['value'],
        unit=data.get('unit', ''),
        notes=data.get('notes', '')
    )

    db.session.add(indicator)
    db.session.commit()

    return jsonify(indicator.to_dict()), 201


@app.route('/api/health-reports', methods=['GET'])
@jwt_required()
def get_health_reports():
    user_id = get_jwt_identity()
    pet_id = request.args.get('pet_id')
    if pet_id:
        reports = HealthReport.query.filter_by(pet_id=pet_id).order_by(HealthReport.generated_at.desc()).all()
    else:
        pets = Pet.query.filter_by(user_id=user_id).all()
        pet_ids = [p.id for p in pets]
        reports = HealthReport.query.filter(HealthReport.pet_id.in_(pet_ids)).order_by(HealthReport.generated_at.desc()).all()
    return jsonify([r.to_dict() for r in reports])


@app.route('/api/health-reports/generate', methods=['POST'])
@jwt_required()
def generate_health_report():
    user_id = get_jwt_identity()
    data = request.get_json()
    pet_id = data['pet_id']

    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    health_score = pet.calculate_health_score()
    chronic_diseases = ChronicDisease.query.filter_by(pet_id=pet_id).all()
    indicators = HealthIndicator.query.filter_by(pet_id=pet_id).order_by(HealthIndicator.recorded_at.desc()).limit(10).all()

    summary = f"{pet.name}的综合健康评分为{health_score}分。"
    recommendations = []

    if pet.is_elderly:
        summary += "作为老年宠物，需要特别关注健康状况。"
        recommendations.append("定期体检频率建议增加至每3个月一次")

    for disease in chronic_diseases:
        summary += f"目前患有{disease.disease_name}({disease.severity_text})。"
        if disease.status == 'active':
            recommendations.append(f"继续坚持{disease.disease_name}的治疗方案")
        elif disease.status == 'controlled':
            recommendations.append(f"{disease.disease_name}控制良好，继续维持当前方案")

    report = HealthReport(
        pet_id=pet_id,
        report_type='monthly',
        report_data=json.dumps({
            'chronic_diseases': [d.to_dict() for d in chronic_diseases],
            'recent_indicators': [i.to_dict() for i in indicators]
        }),
        health_score=health_score,
        summary=summary,
        recommendations='\n'.join(recommendations)
    )

    db.session.add(report)
    db.session.commit()

    return jsonify(report.to_dict()), 201


@app.route('/api/ai/health-analysis', methods=['POST'])
@jwt_required()
def ai_health_analysis():
    user_id = get_jwt_identity()
    data = request.get_json()
    pet_id = data['pet_id']
    analysis_type = data.get('analysis_type', 'symptom_checker')

    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    input_data = json.dumps(data.get('symptoms', {}))

    if analysis_type == 'symptom_checker':
        symptoms = data.get('symptoms', [])
        possible_conditions = []
        recommendations = []

        if '呕吐' in symptoms or '腹泻' in symptoms:
            possible_conditions.append('消化系统问题')
            recommendations.append('建议暂时禁食观察，如持续请及时就医')

        if '咳嗽' in symptoms or '喘息' in symptoms:
            possible_conditions.append('呼吸道问题或心脏问题')
            recommendations.append('建议检查心肺功能')

        if '多饮多尿' in symptoms:
            possible_conditions.append('肾脏问题或糖尿病')
            recommendations.append('建议检查肾功能和血糖')

        if '关节僵硬' in symptoms or '跛行' in symptoms:
            possible_conditions.append('关节炎')
            recommendations.append('建议补充软骨素，减少剧烈运动')

        result = json.dumps({'possible_conditions': possible_conditions})
        confidence = min(0.7 + len(possible_conditions) * 0.1, 0.95)
        recommendations_text = '\n'.join(recommendations) or '未检测到明显风险，建议继续观察'

    elif analysis_type == 'health_risk':
        risk_factors = []
        if pet.age >= 10:
            risk_factors.append('高龄风险')
        if pet.weight and pet.weight > 10:
            risk_factors.append('超重风险')

        result = json.dumps({'risk_factors': risk_factors})
        confidence = 0.85
        recommendations_text = '保持定期体检，注意观察宠物行为变化'

    elif analysis_type == 'nutrition_analysis':
        result = json.dumps({'analysis': '营养分析完成'})
        confidence = 0.8
        recommendations_text = f'{pet.name}的营养需求分析：建议蛋白质含量25-30%，脂肪10-15%，根据年龄和健康状况调整'

    analysis = AIHealthAnalysis(
        user_id=user_id,
        pet_id=pet_id,
        analysis_type=analysis_type,
        input_data=input_data,
        result=result,
        confidence=confidence,
        recommendations=recommendations_text
    )

    db.session.add(analysis)
    db.session.commit()

    return jsonify(analysis.to_dict()), 201


@app.route('/api/nutrition/plans', methods=['GET'])
@jwt_required()
def get_nutrition_plans():
    user_id = get_jwt_identity()
    plans = NutritionPlan.query.filter_by(user_id=user_id).all()
    return jsonify([p.to_dict() for p in plans])


@app.route('/api/nutrition/plans', methods=['POST'])
@jwt_required()
def create_nutrition_plan():
    user_id = get_jwt_identity()
    data = request.get_json()

    plan = NutritionPlan(
        user_id=user_id,
        pet_id=data['pet_id'],
        plan_name=data.get('plan_name', '个性化营养计划'),
        calories_target=data.get('calories_target'),
        protein_ratio=data.get('protein_ratio'),
        fat_ratio=data.get('fat_ratio'),
        carb_ratio=data.get('carb_ratio'),
        special_requirements=data.get('special_requirements', ''),
        recommended_foods=json.dumps(data.get('recommended_foods', [])),
        feeding_schedule=json.dumps(data.get('feeding_schedule', []))
    )

    db.session.add(plan)
    db.session.commit()

    return jsonify(plan.to_dict()), 201


@app.route('/api/nutrition/foods', methods=['GET'])
def get_nutrition_foods():
    pet_type = request.args.get('pet_type', 'all')
    age = request.args.get('age', 'all')
    query = NutritionFood.query

    if pet_type != 'all':
        query = query.filter_by(target_pet_type=pet_type)
    if age != 'all':
        query = query.filter_by(target_age=age)

    foods = query.all()
    return jsonify([f.to_dict() for f in foods])


@app.route('/api/nutrition/recommend', methods=['POST'])
@jwt_required()
def recommend_nutrition():
    user_id = get_jwt_identity()
    data = request.get_json()
    pet_id = data['pet_id']

    pet = Pet.query.filter_by(id=pet_id, user_id=user_id).first()
    if not pet:
        return jsonify({'error': '宠物不存在'}), 404

    recommendations = []
    chronic_diseases = ChronicDisease.query.filter_by(pet_id=pet_id).all()
    disease_types = [d.disease_type for d in chronic_diseases]

    foods = NutritionFood.query.filter_by(target_pet_type=pet.type).all()

    for food in foods:
        features = json.loads(food.special_features) if food.special_features else []
        match_score = 0

        if pet.is_elderly and food.target_age in ['senior', 'all']:
            match_score += 2
        if 'kidney' in disease_types and 'kidney_friendly' in features:
            match_score += 3
        if 'arthritis' in disease_types and 'joint_support' in features:
            match_score += 3
        if 'heart' in disease_types and 'heart' in str(food.special_features).lower():
            match_score += 2

        if match_score >= 2:
            recommendations.append({
                **food.to_dict(),
                'match_score': match_score
            })

    recommendations.sort(key=lambda x: -x['match_score'])
    return jsonify(recommendations[:5])


@app.route('/api/hospice/services', methods=['GET'])
def get_hospice_services():
    services = HospiceService.query.all()
    return jsonify([s.to_dict() for s in services])


@app.route('/api/hospice/orders', methods=['GET'])
@jwt_required()
def get_hospice_orders():
    user_id = get_jwt_identity()
    orders = HospiceOrder.query.filter_by(user_id=user_id).order_by(HospiceOrder.created_at.desc()).all()
    return jsonify([o.to_dict() for o in orders])


@app.route('/api/hospice/orders', methods=['POST'])
@jwt_required()
def create_hospice_order():
    user_id = get_jwt_identity()
    data = request.get_json()

    service = HospiceService.query.get(data.get('service_id'))
    base_price = service.base_price if service else 0

    order = HospiceOrder(
        user_id=user_id,
        pet_id=data['pet_id'],
        service_type=data['service_type'],
        scheduled_date=datetime.fromisoformat(data.get('scheduled_date', datetime.utcnow().isoformat())),
        address=data.get('address', ''),
        phone=data.get('phone', ''),
        pet_condition=data.get('pet_condition', ''),
        special_requests=data.get('special_requests', ''),
        total_amount=base_price
    )

    db.session.add(order)
    db.session.commit()

    return jsonify(order.to_dict()), 201


@app.route('/api/hospice/orders/<int:order_id>')
@jwt_required()
def get_hospice_order(order_id):
    user_id = get_jwt_identity()
    order = HospiceOrder.query.filter_by(id=order_id, user_id=user_id).first()
    if not order:
        return jsonify({'error': '订单不存在'}), 404
    return jsonify(order.to_dict())


@app.route('/api/hospice/orders/<int:order_id>', methods=['PUT'])
@jwt_required()
def update_hospice_order(order_id):
    user_id = get_jwt_identity()
    order = HospiceOrder.query.filter_by(id=order_id, user_id=user_id).first()
    if not order:
        return jsonify({'error': '订单不存在'}), 404

    data = request.get_json()
    if 'status' in data:
        order.status = data['status']
    if 'payment_status' in data:
        order.payment_status = data['payment_status']

    db.session.commit()
    return jsonify(order.to_dict())


@app.route('/api/reminders', methods=['GET'])
@jwt_required()
def get_reminders():
    user_id = get_jwt_identity()
    reminders = Reminder.query.filter_by(user_id=user_id).order_by(Reminder.remind_time).all()
    return jsonify([r.to_dict() for r in reminders])


@app.route('/api/reminders', methods=['POST'])
@jwt_required()
def create_reminder():
    user_id = get_jwt_identity()
    data = request.get_json()

    remind_time = datetime.strptime(data['remind_time'], '%H:%M').time()

    reminder = Reminder(
        user_id=user_id,
        pet_id=data['pet_id'],
        title=data['title'],
        content=data.get('content', ''),
        type=data.get('type', 'other'),
        remind_time=remind_time,
        repeat_type=data.get('repeat_type', 'once'),
        dosage=data.get('dosage', '')
    )

    db.session.add(reminder)
    db.session.commit()

    return jsonify(reminder.to_dict()), 201


@app.route('/api/reminders/<int:reminder_id>/complete', methods=['PUT'])
@jwt_required()
def complete_reminder(reminder_id):
    user_id = get_jwt_identity()
    reminder = Reminder.query.filter_by(id=reminder_id, user_id=user_id).first()
    if not reminder:
        return jsonify({'error': '提醒不存在'}), 404

    reminder.is_completed = True
    reminder.completed_at = datetime.utcnow()
    db.session.commit()

    return jsonify(reminder.to_dict())


@app.route('/api/posts', methods=['GET'])
def get_posts():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    tag = request.args.get('tag', '')

    query = Post.query.order_by(Post.created_at.desc())

    if tag:
        query = query.filter(Post.tags.contains(tag))

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    posts = pagination.items

    return jsonify({
        'posts': [post.to_dict() for post in posts],
        'total': pagination.total,
        'page': page,
        'per_page': per_page
    })


@app.route('/api/posts', methods=['POST'])
@jwt_required()
def create_post():
    user_id = get_jwt_identity()
    data = request.get_json()

    post = Post(
        user_id=user_id,
        pet_id=data.get('pet_id'),
        content=data['content'],
        images=data.get('images', ''),
        tags=json.dumps(data.get('tags', []))
    )

    db.session.add(post)
    db.session.commit()

    return jsonify(post.to_dict()), 201


@app.route('/api/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    post = Post.query.get_or_404(post_id)
    return jsonify(post.to_dict())


@app.route('/api/posts/<int:post_id>/like', methods=['POST'])
@jwt_required()
def like_post(post_id):
    user_id = get_jwt_identity()
    post = Post.query.get_or_404(post_id)

    existing_like = Like.query.filter_by(post_id=post_id, user_id=user_id).first()
    if existing_like:
        return jsonify({'error': '已经点赞过了'}), 400

    like = Like(post_id=post_id, user_id=user_id)
    db.session.add(like)

    post.likes_count += 1
    db.session.commit()

    return jsonify({'message': '点赞成功', 'likes_count': post.likes_count})


@app.route('/api/posts/<int:post_id>/comments', methods=['GET'])
def get_comments(post_id):
    comments = Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at).all()
    return jsonify([c.to_dict() for c in comments])


@app.route('/api/posts/<int:post_id>/comments', methods=['POST'])
@jwt_required()
def create_comment(post_id):
    user_id = get_jwt_identity()
    data = request.get_json()

    comment = Comment(
        post_id=post_id,
        user_id=user_id,
        content=data['content']
    )

    post = Post.query.get_or_404(post_id)
    post.comments_count += 1

    db.session.add(comment)
    db.session.commit()

    return jsonify(comment.to_dict()), 201


@app.route('/api/doctors', methods=['GET'])
def get_doctors():
    doctors = Doctor.query.all()
    return jsonify([d.to_dict() for d in doctors])


@app.route('/api/consultations', methods=['POST'])
@jwt_required()
def create_consultation():
    user_id = get_jwt_identity()
    data = request.get_json()

    doctor = Doctor.query.get(data['doctor_id'])
    fee = doctor.fee if doctor else 29.9

    consultation = Consultation(
        user_id=user_id,
        pet_id=data['pet_id'],
        doctor_id=data['doctor_id'],
        type=data.get('type', 'text'),
        description=data.get('description', ''),
        fee=fee
    )

    db.session.add(consultation)

    if doctor:
        doctor.consultation_count += 1

    db.session.commit()

    return jsonify(consultation.to_dict()), 201


@app.route('/api/consultations/<int:consultation_id>', methods=['PUT'])
@jwt_required()
def update_consultation(consultation_id):
    user_id = get_jwt_identity()
    consultation = Consultation.query.filter_by(id=consultation_id, user_id=user_id).first()
    if not consultation:
        return jsonify({'error': '问诊不存在'}), 404

    data = request.get_json()
    if 'status' in data:
        consultation.status = data['status']
    if 'doctor_response' in data:
        consultation.doctor_response = data['doctor_response']

    db.session.commit()
    return jsonify(consultation.to_dict())


@app.route('/api/member/subscribe', methods=['POST'])
@jwt_required()
def subscribe_member():
    user_id = get_jwt_identity()
    data = request.get_json()
    plan_type = data['plan_type']

    prices = {'monthly': 29.9, 'quarterly': 79.9, 'yearly': 239.9}
    durations = {'monthly': 30, 'quarterly': 90, 'yearly': 365}

    subscription = MemberSubscription(
        user_id=user_id,
        plan_type=plan_type,
        amount=prices.get(plan_type, 29.9),
        end_date=datetime.utcnow() + timedelta(days=durations.get(plan_type, 30))
    )

    user = User.query.get(user_id)
    user.member_level = 'vip'
    user.member_expire_at = subscription.end_date

    db.session.add(subscription)
    db.session.commit()

    return jsonify(subscription.to_dict()), 201


@app.route('/api/member/subscriptions', methods=['GET'])
@jwt_required()
def get_subscriptions():
    user_id = get_jwt_identity()
    subscriptions = MemberSubscription.query.filter_by(user_id=user_id).order_by(MemberSubscription.start_date.desc()).all()
    return jsonify([s.to_dict() for s in subscriptions])


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
