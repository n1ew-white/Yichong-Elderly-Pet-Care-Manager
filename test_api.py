import requests
import json

BASE_URL = 'http://localhost:5000/api'

def test_api():
    print("测试颐宠 API...")
    print("=" * 50)

    print("\n1. 测试健康检查接口...")
    response = requests.get(f'{BASE_URL}/health')
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")

    print("\n2. 测试获取帖子列表...")
    response = requests.get(f'{BASE_URL}/posts')
    print(f"状态码: {response.status_code}")
    data = response.json()
    print(f"帖子总数: {data.get('total', 0)}")
    if data.get('posts'):
        print(f"最新帖子: {data['posts'][0]['content'][:50]}...")

    print("\n3. 测试获取医生列表...")
    response = requests.get(f'{BASE_URL}/doctors')
    print(f"状态码: {response.status_code}")
    doctors = response.json()
    print(f"医生总数: {len(doctors)}")
    for doctor in doctors[:3]:
        print(f"  - {doctor['name']} ({doctor['title']})")

    print("\n4. 测试用户登录...")
    login_data = {
        'openid': 'test_user_001'
    }
    response = requests.post(f'{BASE_URL}/user/login', json=login_data)
    print(f"状态码: {response.status_code}")
    if response.status_code == 200:
        login_result = response.json()
        print(f"登录成功! 用户ID: {login_result['user']['id']}")
        token = login_result.get('access_token')
        print(f"JWT Token: {token[:50]}...")

        headers = {'Authorization': f'Bearer {token}'}

        print("\n5. 测试获取宠物列表...")
        response = requests.get(f'{BASE_URL}/pets', headers=headers)
        print(f"状态码: {response.status_code}")
        pets = response.json()
        print(f"宠物数量: {len(pets)}")
        for pet in pets:
            print(f"  - {pet['name']} ({pet['type']}, {pet['age']}岁) - 老年宠物: {pet['is_elderly']}")

        print("\n6. 测试获取提醒列表...")
        response = requests.get(f'{BASE_URL}/reminders', headers=headers)
        print(f"状态码: {response.status_code}")
        reminders = response.json()
        print(f"提醒数量: {len(reminders)}")
        for reminder in reminders[:3]:
            print(f"  - {reminder['title']} ({reminder['pet_name']}) - {reminder['remind_time']}")

    print("\n" + "=" * 50)
    print("API测试完成!")

if __name__ == '__main__':
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("错误: 无法连接到服务器。请确保Flask应用正在运行 (python app.py)")
    except Exception as e:
        print(f"错误: {e}")
