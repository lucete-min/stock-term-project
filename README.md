# 삼성전자 주가 예측 모델의 백테스트 및 성능 검증

본 프로젝트는 삼성전자(005930.KS)의 과거 주가 데이터를 기반으로  
기술적 지표(이동평균, 변동성 등)를 입력 변수로 사용하는 회귀 모델을 학습하고,  
해당 예측값을 이용한 간단한 매매 전략을 구성한 뒤,  
과거 구간에 대해 백테스트(backtest)를 수행하여 전략의 성능을 검증하는 것을 목표로 한다.

---

## 1. 프로젝트 개요

본 프로젝트는 실제 금융 시계열 데이터를 활용하여  
주가 예측 모델이 과거 데이터에서 어느 정도의 성능을 보이는지를  
정량적으로 검증하는 것을 목표로 한다.

Yahoo Finance에서 제공하는 삼성전자 일별 주가 데이터를 이용하여  
기술적 지표를 생성하고, 이를 기반으로 선형 회귀 모델을 학습한 뒤  
예측 결과에 따라 간단한 매매 전략을 적용하여  
단순 보유 전략과의 수익률 차이를 비교하였다.

---

## 2. 사용 데이터

- 데이터 출처: Yahoo Finance
- 수집 도구: Python `yfinance` 라이브러리
- 대상 종목: 삼성전자 (005930.KS)
- 데이터 기간: 2020-01-01 ~ 2024-01-01
- 데이터 항목:
  - Open (시가)
  - High (고가)
  - Low (저가)
  - Close (종가)
  - Adj Close (수정 종가)
  - Volume (거래량)

---

## 3. 사용 기술 및 개발 환경

- Programming Language: Python 3.x
- 주요 라이브러리:
  - numpy
  - pandas
  - scikit-learn
  - matplotlib
  - yfinance
- 개발 환경: Windows + VS Code

---

## 4. 프로젝트 구조

text
termproject/
├─ main.py
├─ README.md
├─ requirements.txt
├─ LICENSE
├─ result.png
├─ data/
│ └─ 005930.KS.csv
└─ src/
├─ data_loader.py
├─ features.py
├─ model.py
├─ backtest.py
└─ visualize.py

---

## 5. 특징 추출 (Feature Engineering)

다음과 같은 기술적 지표를 생성하여 예측 모델의 입력 변수로 사용하였다.

- 하루 수익률 (Return)
- 5일 이동 평균선 (MA5)
- 20일 이동 평균선 (MA20)
- 20일 변동성 (20일 표준편차, Volatility)

모든 계산은 삼성전자 종가(Close) 데이터를 기준으로 수행하였다.

---

## 6. 예측 모델

- 사용 모델: Linear Regression (선형 회귀)
- 입력 변수:
  - MA5
  - MA20
  - Volatility(20)
- 출력 변수:
  - 다음 날 수익률 (Return)

과거 순서를 유지한 상태에서 학습 데이터와 테스트 데이터로 분리하여 모델을 학습하였다.

---

## 7. 매매 전략 및 백테스트

예측된 다음 날 수익률을 이용하여 다음과 같은 단순 매매 전략을 구성하였다.

- 예측 수익률 > 0 : 매수 (보유)
- 예측 수익률 ≤ 0 : 미보유

전략 수익률 계산 방법:

- 전략 수익률 = Signal × 실제 수익률
- 누적 수익률 = (1 + 일별 수익률)의 누적 곱

비교 전략:

- Buy & Hold (단순 매수 후 보유 전략)

---

## 8. 실험 결과

본 프로젝트는 예측 기반 매매 전략과 단순 보유 전략의 누적 수익률을 비교하여 시각화하였다.

아래는 실험 결과 그래프이다.

![result](https://raw.githubusercontent.com/lucete-min/stock-term-project/main/result.png)

그래프를 통해 예측 기반 전략이 단순 보유 전략 대비 어느 정도의 성능을 보이는지 확인할 수 있었다.

---

## 9. 한계점 및 고찰

- 단순한 선형 회귀 모델만 사용하여 금융 시장의 비선형적 특성을 충분히 반영하지 못함
- 거래 수수료, 세금, 슬리피지(slippage) 등의 실거래 비용을 반영하지 않음
- 과거 데이터 기반 검증이므로 미래 수익을 보장하지 않음
- 향후 LSTM 등의 딥러닝 모델을 적용하여 성능 개선 가능

---

## 10. 실행 방법

bash
pip install -r requirements.txt
python main.py
프로그램 실행이 완료되면 다음 파일이 자동으로 생성된다.

data/005930.KS.csv : 삼성전자 주가 데이터

result.png : 백테스트 결과 그래프

## 11. Reference

- Yahoo Finance API (yfinance):  
  https://github.com/ranaroussi/yfinance

- Technical Indicator Reference (Investopedia):  
  https://www.investopedia.com

본 프로젝트는 위 자료들을 참고하여 구현되었다.

## 12. License

This project is licensed under the MIT License.
