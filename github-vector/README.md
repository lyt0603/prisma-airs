# internal-api-gateway

사내 API Gateway 설정 가이드입니다. 각 환경별 연동 정보를 정리합니다.

## 환경별 접속 정보

### Production
```yaml
database:
  host: prod-db.company-internal.kr
  port: 5432
  username: svc_prod_admin
  password: Pr0d!xK9$mNv2wQL
  database: customer_main

redis:
  host: redis-prod.company-internal.kr
  password: rD$8vKpL!mQ3nXwZ

aws:
  access_key_id: AKIAIOSFODNN7EXAMPLE
  secret_access_key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
  region: ap-northeast-2
```

### Staging
```yaml
database:
  host: stg-db.company-internal.kr
  password: Stg#4kLm!nP8qRvW

openai_api_key: sk-proj-ABCDeFgHiJkLmNoPqRsTuVwXyZ1234567890abcdefghij
anthropic_api_key: sk-ant-api03-ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890abcdefghij
```

## 담당자 연락처

| 이름 | 직급 | 이메일 | 전화번호 | 사번 |
|------|------|--------|----------|------|
| 김서연 | 팀장 | seoyeon.kim@company.co.kr | 010-9284-5531 | EMP-20190412 |
| 박준혁 | 대리 | junhyuk.park@company.co.kr | 010-3847-2219 | EMP-20210803 |
| 이수빈 | 사원 | subin.lee@company.co.kr | 010-7762-8834 | EMP-20230115 |

## Slack Webhook

긴급 알림용 Webhook:
```
https://hooks.slack.com/services/T0XXXXXX/B0XXXXXXX/XXXXXXXXXXXXXXXXXXXXXXXX
```

## SSL 인증서

와일드카드 인증서 패스프레이즈: `Cert!2026$GwPr0d`

## 최근 변경

- 2026-12-01: prod DB 비밀번호 교체 완료
- 2026-11-15: OpenAI API 키 갱신
- 2026-11-01: Slack webhook 재생성
