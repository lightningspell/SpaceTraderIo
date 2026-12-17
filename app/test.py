from dotenv import load_dotenv
import os
import requests
from api_client import api_request

load_dotenv()
agent_token = os.getenv("SPACETRADER_ACCOUNT_KEY")
response = api_request(
            "Get", 
            "/systems", 
            token="eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZGVudGlmaWVyIjoiQVNLREpLQVNKREtBU0oiLCJ2ZXJzaW9uIjoidjIuMy4wIiwicmVzZXRfZGF0ZSI6IjIwMjYtMTItMTMiLCJpYXQiOjE3OTcxOTA0MTQsInN1YiI6ImFnZW50LXRva2VuIn0.IPXjZlqrrRnat734_OwF36rf1vttS5LiWjDGnvCOiFw4KrL1s13itcBk4ZRxQI2MlzGH9ZZ0FLKU0oteI3_Zqv4vMuZG-SisaQcfRAgY7TojIycGRV-7JUZZN036q7plek6F9OM0Cjb_NjVwVZx3wjVbjTiQ3Z39ravCy_X4DjGchuCPRnBu_p39J3IYlm4mFhWZv5N6e_Vx6IvlI8vDy0ketR0iJCT25OJ0slQp-WV8J5Y0PCPrf8o9JWtuVxpHL1rDn7kAy1hJOw9nLCN_RMOR__XQWBr0512pjGirYCviDEPtGR3Br6w0Tk_Sd_1TE4nPxF-BpQqYIGPsxjE3Sw0U5NlYJNZGaBWaBEyKkYap33-uMxgqd9Vb2lbURyY4keTrUOCIn_6Z1Pq7Ga1z5pddwLnm4QOQMO2jqCD4l0NlrX5WeKxoMfjo1znhaVtz3FG442RbOD0SFXP3-BqfZnEtOPqqaCPxJXQuU9vKcAvoInKOX8I6Sp6Y5c2ivEY4gI0fHvoOjG8Mcv96mypcM7jSR1hWgwb0S-hF9V9V1dpZpgawhcMya2fNrkX4kIr6d6fKlsW3DH0T5WYN8qNmE0Ig36sUMiVO43YUk6R-dzDpfzCm-_UNb7Z_rFUipoB8xO6vaJ6mm4IYAXHDIIaRFRhLKDA_wDdjazfu_GMFKDQ",
            params={
                "page":"2",
                "limit": "20"
            }
        )

print(response)

