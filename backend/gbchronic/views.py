from rest_framework.decorators import api_view
from rest_framework.response import Response

from .data import EDUCATION, FOLLOWUPS, INDICATORS, PATIENTS


@api_view(["GET"])
def health(_request):
    return Response({"status": "ok", "service": "gbchronic"})


@api_view(["GET"])
def dashboard(_request):
    alerts = [
        {"patient": "李明", "message": "收缩压 151 mmHg，血糖 8.6 mmol/L", "level": "高"},
        {"patient": "陈晓", "message": "随访任务 4 天后到期", "level": "中"},
    ]
    adherence = {"taken": 86, "missed": 14}
    return Response(
        {
            "patients": PATIENTS,
            "indicators": INDICATORS,
            "followups": FOLLOWUPS,
            "education": EDUCATION,
            "alerts": alerts,
            "adherence": adherence,
            "qualityReport": {"managedPatients": 128, "followupRate": 92, "alertClosedRate": 81},
        }
    )
