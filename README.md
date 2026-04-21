# <mark> Business Requirement Document (BRD)<mark>

**Project: Stock Market Analysis (Yahoo Finance Dataset)**

<mark>1. Objective<mark>


To analyze historical stock data in order to:
Identify price trends
Measure risk (volatility)
Support investment decision-making
Detect trading opportunities




**Reports on price_trends:**
I used the closing price and moving averages to identify whether the stock was in an upward or downward trend. If the closing price stayed above the 20-day moving average, I treated it as bullish. I also compared the 20-day and 50-day moving averages to confirm the broader trend direction.

**Reports on Measure Risk(volatility)**
“The stock experienced extreme volatility in the early period, indicating high market uncertainty and elevated investment risk.”

<mark>2.Business Problem<mark>


Investors and stakeholders want to answer:
Which stocks are growing consistently?
Which stocks are risky or volatile?
When is the best time to buy or sell?

<mark>3. Data Source<mark>


Yahoo Finance dataset (CSV)
Columns:
Date, Open, High, Low, Close, Volume, Dividends, Stock Splits

<mark>4. Stakeholders<mark>


Investors
Portfolio Managers
Financial Analysts
Trading Teams

<mark>5. Key Metrics (KPIs)<mark>


KPI
Description
Daily Return
% change in closing price
Moving Average
Trend indicator
Volatility
Risk level (std deviation)
Trading Volume
Market activity
Price Range
High - Low (daily fluctuation)


<mark>6.  Analysis Requirements<mark>

**Volatility Analysis**
Calculate standard deviation of returns
Identify high-risk periods

**Volume Analysis**
Detect high trading activity days
Correlate volume with price movement

**Moving Average Analysis**
20-day / 50-day moving average
Identify buy/sell signals

**Event Impact Analysis**
Analyze effect of:
Dividends
Stock splits



<mark>7. Expected Deliverables<mark>


 Line chart (price trend)
 Histogram (returns distribution)
 Bar chart (volume)
 Moving average plots
 Summary report with insights



 <mark>Real-World Data Analyst Questions<mark>


 Basic Business Questions
What is the overall trend of the stock?
What is the average daily return?
Which day had the highest price change?


 <mark>Intermediate Questions<mark>


When did the stock show high volatility?
Is there a relationship between volume and price movement?
What is the best performing month/year?


<mark>Advanced Business Questions<mark>


Can we identify buy/sell signals using moving averages?
What is the risk-adjusted return?
How does this stock compare with market benchmarks?


<mark>Decision-Making Questions (Very Important)<mark>


    Should we invest in this stock long-term?
    What is the risk level for investors?
    When is the optimal entry and exit point?
  

<mark>Predictive / Strategic Questions<mark>


    Can we predict future prices using historical data?
    What factors influence price movement the most?
    Can we detect anomalies or sudden market shocks?

<mark>Example Insight (What Analyst Might Say)<mark>


    “The stock shows a steady upward trend with moderate volatility. High trading volumes coincide with price spikes, indicating strong market interest. A moving average crossover suggests a potential buy signal.”

<mark>Pro-Level Understanding<mark>


    This dataset is used in real companies to:
    Build trading strategies
    Perform risk analysis
    Create financial dashboards
    Support AI/ML stock prediction models



