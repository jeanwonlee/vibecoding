# §11.3 도서관 대출 통계 가상 예제

원고의 A와 B 설계에서 입력 CSV의 열 이름과 날짜 표기만 바뀌는 상황을 재현한다.
실제 개인정보나 도서관 자료는 포함하지 않는다.

| 버전 | 설계 | 입력 |
|---|---|---|
| coupled_v1 | A: 원본 행을 집계와 보고서에 전달 | data/loans_v1.csv |
| coupled_v2 | A: 새 입력에 맞춘 집계와 보고서 | data/loans_v2.csv |
| boundary_v1 | B: 입력에서 공통 대출 기록으로 변환 | data/loans_v1.csv |
| boundary_v2 | B: 새 입력에 맞춘 입력 변환 | data/loans_v2.csv |

Python 3.12 표준 라이브러리만 사용한다. 이 폴더에서 다음을 실행한다.

```sh
python -B verify_example.py
```

저장소 루트에서는 `python -B ko/examples/11-3-library-loans/verify_example.py`로 실행할 수 있다.

네 버전의 정상 출력은 모두 2026-10 대출 1건, 2026-11 대출 3건, 서로 다른 도서 번호 2개다.
검사 5건은 정상 입력 출력, 제목 행만 있는 입력, 도서 번호의 앞자리 0과 반복 대출,
잘못된 입력 거부, 실제 변경 소스 파일을 확인한다.

A의 두 버전은 monthly.py와 report.py가 다르고, B의 두 버전은 loan_source.py만 다르다.
데이터와 검사 파일은 원고의 수정 소스 파일 수에서 제외한다.
B에는 오류 검사가 추가되어 있어 오류 입력의 동작까지 A와 같다고 주장하지 않는다.

검사 기록 `verification-2026-11-29.log`는 Windows, Python 3.12.14에서 수행한 기존 실행이다.
이 예제는 작성한 소스의 의존 관계를 설명하며 Agentless나 SWE-agent로 직접 수정한 성능 실험이 아니다.
