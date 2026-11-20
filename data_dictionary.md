

\# Bluestock Mutual Fund Analytics – Data Dictionary



\*\*Author:\*\* Koushalya Palei  

\*\*Project:\*\* Mutual Fund Analytics  

\*\*Phase:\*\* Day 2 – Data Cleaning and SQL Database Design  

\*\*Database:\*\* SQLite (`bluestock\_mf.db`)



\---



\## 1. Project Overview



This project analyzes mutual fund data using Python, Pandas, SQL, and SQLite.



The source datasets were cleaned, validated, and loaded into a relational database for analytical queries.



The project contains 10 cleaned datasets.



\## 2. Cleaned Dataset Summary



| Dataset | Cleaned CSV | Rows |

|---|---|---:|

| Fund Master | fund\_master\_cleaned.csv | 40 |

| NAV History | nav\_history\_cleaned.csv | 46,000 |

| Investor Transactions | investor\_transactions\_cleaned.csv | 32,778 |

| Scheme Performance | scheme\_performance\_cleaned.csv | 40 |

| AUM by Fund House | aum\_by\_fund\_house\_cleaned.csv | 90 |

| Portfolio Holdings | portfolio\_holdings\_cleaned.csv | 322 |

| Benchmark Indices | benchmark\_indices\_cleaned.csv | 8,050 |

| Monthly SIP Inflows | monthly\_sip\_inflows\_cleaned.csv | 48 |

| Category Inflows | category\_inflows\_cleaned.csv | 144 |

| Industry Folio Count | industry\_folio\_count\_cleaned.csv | 21 |



\*\*Total cleaned source records: 87,533\*\*



The date dimension contains an additional 1,306 distinct dates.



\---



\## 3. Dataset Column Definitions



\### 3.1 Fund Master



\*\*Source:\*\* fund\_master\_cleaned.csv  

\*\*Database table:\*\* dim\_fund  

\*\*Rows:\*\* 40



| Column | Data Type | Business Definition |

|---|---|---|

| amfi\_code | INTEGER | Unique mutual fund scheme identifier |

| fund\_house | TEXT | Name of the mutual fund company |

| scheme\_name | TEXT | Mutual fund scheme name |

| category | TEXT | Main investment category |

| sub\_category | TEXT | Specific scheme category |

| plan | TEXT | Scheme plan type |

| launch\_date | DATE | Scheme launch date |

| benchmark | TEXT | Benchmark index |

| expense\_ratio\_pct | REAL | Annual expense ratio percentage |

| exit\_load\_pct | REAL | Exit load percentage |

| min\_sip\_amount | REAL | Minimum SIP investment |

| min\_lumpsum\_amount | REAL | Minimum lump sum investment |

| fund\_manager | TEXT | Fund manager name |

| risk\_category | TEXT | Risk classification |

| sebi\_category\_code | TEXT | SEBI category identifier |



\*\*Primary Key:\*\* amfi\_code



\### 3.2 NAV History



\*\*Source:\*\* nav\_history\_cleaned.csv  

\*\*Database table:\*\* fact\_nav  

\*\*Rows:\*\* 46,000



| Column | Data Type | Business Definition |

|---|---|---|

| amfi\_code | INTEGER | Mutual fund scheme identifier |

| date | DATE | NAV observation date |

| nav | REAL | Net Asset Value per unit |



\*\*Foreign Key:\*\* amfi\_code references dim\_fund(amfi\_code).



Cleaning: Dates were converted, records sorted by scheme and date, duplicates removed, and NAV values validated to be greater than zero. No missing NAV values were present, so no forward filling was necessary.



\### 3.3 Investor Transactions



\*\*Source:\*\* investor\_transactions\_cleaned.csv  

\*\*Database table:\*\* fact\_transactions  

\*\*Rows:\*\* 32,778



| Column | Data Type | Business Definition |

|---|---|---|

| investor\_id | TEXT | Investor identifier |

| transaction\_date | DATE | Transaction date |

| amfi\_code | INTEGER | Mutual fund scheme identifier |

| transaction\_type | TEXT | SIP, Lumpsum, or Redemption |

| amount\_inr | REAL | Transaction amount in INR |

| state | TEXT | Investor state |

| city | TEXT | Investor city |

| city\_tier | TEXT | City classification |

| age\_group | TEXT | Investor age group |

| gender | TEXT | Investor gender |

| annual\_income\_lakh | REAL | Annual income in lakh |

| payment\_mode | TEXT | Transaction payment method |

| kyc\_status | TEXT | KYC verification status |



\*\*Foreign Key:\*\* amfi\_code references dim\_fund(amfi\_code).



Cleaning: Transaction types were standardized, dates converted, amounts validated as positive, and KYC status standardized.



\### 3.4 Scheme Performance



\*\*Source:\*\* scheme\_performance\_cleaned.csv  

\*\*Database table:\*\* fact\_performance  

\*\*Rows:\*\* 40



| Column | Data Type | Business Definition |

|---|---|---|

| amfi\_code | INTEGER | Scheme identifier |

| scheme\_name | TEXT | Scheme name |

| fund\_house | TEXT | Mutual fund company |

| category | TEXT | Scheme category |

| plan | TEXT | Scheme plan |

| return\_1yr\_pct | REAL | One-year return percentage |

| return\_3yr\_pct | REAL | Three-year return percentage |

| return\_5yr\_pct | REAL | Five-year return percentage |

| benchmark\_3yr\_pct | REAL | Three-year benchmark return |

| alpha | REAL | Excess return measure |

| beta | REAL | Market sensitivity measure |

| sharpe\_ratio | REAL | Risk-adjusted return measure |

| sortino\_ratio | REAL | Downside risk-adjusted return |

| std\_dev\_ann\_pct | REAL | Annualized standard deviation |

| max\_drawdown\_pct | REAL | Maximum observed decline |

| aum\_crore | REAL | Scheme assets under management in crore |

| expense\_ratio\_pct | REAL | Scheme expense ratio |

| morningstar\_rating | REAL | Morningstar rating |

| risk\_grade | TEXT | Scheme risk grade |

| return\_anomaly\_flag | INTEGER | Flag for unusual return values |



\*\*Foreign Key:\*\* amfi\_code references dim\_fund(amfi\_code).



Cleaning: Numeric performance fields were converted and expense ratios validated against the 0.1%–2.5% range. Return anomalies were flagged for review.



\### 3.5 AUM by Fund House



\*\*Source:\*\* aum\_by\_fund\_house\_cleaned.csv  

\*\*Database table:\*\* fact\_aum  

\*\*Rows:\*\* 90



| Column | Data Type | Business Definition |

|---|---|---|

| date | DATE | AUM reporting date |

| fund\_house | TEXT | Mutual fund company |

| aum\_lakh\_crore | REAL | AUM in lakh crore |

| aum\_crore | REAL | AUM in crore |

| num\_schemes | INTEGER | Number of schemes |



Note: This dataset reports AUM at fund-house level, not individual scheme level.



\### 3.6 Portfolio Holdings



\*\*Source:\*\* portfolio\_holdings\_cleaned.csv  

\*\*Database table:\*\* fact\_portfolio\_holdings  

\*\*Rows:\*\* 322



| Column | Data Type | Business Definition |

|---|---|---|

| amfi\_code | INTEGER | Scheme identifier |

| stock\_symbol | TEXT | Stock trading symbol |

| stock\_name | TEXT | Company or stock name |

| sector | TEXT | Business sector |

| weight\_pct | REAL | Portfolio allocation percentage |

| market\_value\_cr | REAL | Market value in crore |

| current\_price\_inr | REAL | Current stock price in INR |

| portfolio\_date | DATE | Portfolio reporting date |



\*\*Foreign Key:\*\* amfi\_code references dim\_fund(amfi\_code).



\### 3.7 Benchmark Indices



\*\*Source:\*\* benchmark\_indices\_cleaned.csv  

\*\*Database table:\*\* fact\_benchmark\_index  

\*\*Rows:\*\* 8,050



| Column | Data Type | Business Definition |

|---|---|---|

| date | DATE | Index observation date |

| index\_name | TEXT | Benchmark index name |

| close\_value | REAL | Index closing value |



\### 3.8 Monthly SIP Inflows



\*\*Source:\*\* monthly\_sip\_inflows\_cleaned.csv  

\*\*Database table:\*\* fact\_sip\_inflows  

\*\*Rows:\*\* 48



| Column | Data Type | Business Definition |

|---|---|---|

| month | DATE | Reporting month |

| sip\_inflow\_crore | REAL | Monthly SIP inflow in crore |

| active\_sip\_accounts\_crore | REAL | Active SIP accounts in crore |

| new\_sip\_accounts\_lakh | REAL | New SIP accounts in lakh |

| sip\_aum\_lakh\_crore | REAL | SIP AUM in lakh crore |

| yoy\_growth\_pct | REAL | Year-over-year growth percentage |



Note: Twelve missing YoY growth values were retained because those values were unavailable in the source data.



\### 3.9 Category Inflows



\*\*Source:\*\* category\_inflows\_cleaned.csv  

\*\*Database table:\*\* fact\_category\_inflows  

\*\*Rows:\*\* 144



| Column | Data Type | Business Definition |

|---|---|---|

| month | DATE | Reporting month |

| category | TEXT | Mutual fund category |

| net\_inflow\_crore | REAL | Net money inflow in crore |



Note: Negative net inflows are valid and represent net outflows.



\### 3.10 Industry Folio Count



\*\*Source:\*\* industry\_folio\_count\_cleaned.csv  

\*\*Database table:\*\* fact\_industry\_folios  

\*\*Rows:\*\* 21



| Column | Data Type | Business Definition |

|---|---|---|

| month | DATE | Reporting month |

| total\_folios\_crore | REAL | Total folios in crore |

| equity\_folios\_crore | REAL | Equity folios in crore |

| debt\_folios\_crore | REAL | Debt folios in crore |

| hybrid\_folios\_crore | REAL | Hybrid folios in crore |

| others\_folios\_crore | REAL | Other folios in crore |



\---



\## 4. Database Schema and Relationships



The SQLite database contains 11 tables.



| Table | Type | Primary Key | Foreign Key |

|---|---|---|---|

| dim\_fund | Dimension | amfi\_code | None |

| dim\_date | Dimension | date\_key | None |

| fact\_nav | Fact | nav\_id | amfi\_code |

| fact\_transactions | Fact | transaction\_id | amfi\_code |

| fact\_performance | Fact | performance\_id | amfi\_code |

| fact\_aum | Fact | aum\_id | None |

| fact\_portfolio\_holdings | Fact | holding\_id | amfi\_code |

| fact\_benchmark\_index | Fact | benchmark\_id | None |

| fact\_sip\_inflows | Fact | sip\_id | None |

| fact\_category\_inflows | Fact | category\_inflow\_id | None |

| fact\_industry\_folios | Fact | folio\_id | None |



The four scheme-related fact tables connect to dim\_fund using amfi\_code.



The dim\_date table stores distinct dates derived from the available source datasets.



\---



\## 5. Data Cleaning and Validation Summary



1\. Converted date columns into a consistent date format.

2\. Converted numeric columns into appropriate numeric types.

3\. Removed duplicate records where applicable.

4\. Validated NAV values greater than zero.

5\. Standardized investor transaction types.

6\. Validated positive transaction amounts.

7\. Standardized KYC status values.

8\. Validated expense ratios.

9\. Added return anomaly flags.

10\. Preserved valid negative category net inflows.

11\. Preserved unavailable SIP YoY growth values as missing.

12\. Verified foreign key integrity after database loading.



\*\*Database verification results:\*\*

\- Cleaned source records loaded: 87,533

\- Distinct dates in dim\_date: 1,306

\- Foreign key violations: 0



\---



\## 6. Analytical SQL Queries



Ten analytical SQL queries were created and executed successfully.



The analysis includes:



1\. Top five schemes by AUM.

2\. Average NAV by month.

3\. SIP year-over-year growth.

4\. Investor transactions by state.

5\. Schemes with expense ratio below 1%.

6\. Top five schemes by three-year returns.

7\. Monthly SIP inflow trend.

8\. Net inflows by mutual fund category.

9\. Top ten sectors by portfolio market value.

10\. Latest AUM by fund house.



\---



\## 7. Tools and Technologies



\- Python

\- Pandas

\- SQLite

\- SQLAlchemy

\- SQL

\- PowerShell

\- Git and GitHub



\---



\## 8. Project Deliverables



\- 10 cleaned CSV datasets in data/processed/

\- SQLite database: bluestock\_mf.db

\- SQL schema: sql/schema.sql

\- Analytical queries: sql/queries.sql

\- Data dictionary: data\_dictionary.md



\*\*Project Status:\*\* Day 2 – Data cleaning and database loading completed. 



