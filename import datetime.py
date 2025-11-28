import datetime
from datetime import datetime, timedelta

now = datetime.now()

future_date = input("전역일 입력> ")
future_date = datetime(future_date)

time_difference = future_date - now

print(f"현재 시간: {now}")
print(f"미래 시간: {future_date}")
print(f"시간 차이: {time_difference}")

print(f"일 수 차이: {time_difference.days}")
print(f"총 초 차이: {time_difference.total_seconds()}")
