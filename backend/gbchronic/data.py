"""Demo data for chronic disease management workflows."""

PATIENTS = [
    {
        "id": 1,
        "name": "李明",
        "diseases": ["I10 高血压", "E11 2型糖尿病"],
        "doctor": "周医生",
        "risk": "高",
        "confirmedDate": "2020-05-12",
        "medications": ["二甲双胍 0.5g bid", "氨氯地平 5mg qd"],
    },
    {
        "id": 2,
        "name": "陈晓",
        "diseases": ["I25 冠心病"],
        "doctor": "王医生",
        "risk": "中",
        "confirmedDate": "2022-09-03",
        "medications": ["阿司匹林 100mg qd", "阿托伐他汀 20mg qn"],
    },
]

INDICATORS = [
    {"date": "06-01", "sbp": 136, "dbp": 86, "glucose": 7.2, "heartRate": 78},
    {"date": "06-02", "sbp": 142, "dbp": 91, "glucose": 8.1, "heartRate": 82},
    {"date": "06-03", "sbp": 128, "dbp": 80, "glucose": 6.8, "heartRate": 76},
    {"date": "06-04", "sbp": 151, "dbp": 95, "glucose": 8.6, "heartRate": 88},
    {"date": "06-05", "sbp": 138, "dbp": 84, "glucose": 7.0, "heartRate": 79},
]

FOLLOWUPS = [
    {"patient": "李明", "dueDate": "2026-06-06", "template": "血压血糖复查", "status": "到期前提醒"},
    {"patient": "陈晓", "dueDate": "2026-06-10", "template": "冠心病用药评估", "status": "待执行"},
]

EDUCATION = [
    {"category": "高血压", "title": "家庭血压监测要点"},
    {"category": "糖尿病", "title": "低升糖指数饮食建议"},
    {"category": "冠心病", "title": "有氧运动强度控制"},
]
