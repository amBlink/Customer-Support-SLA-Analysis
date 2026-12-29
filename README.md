# SupportPulse — Customer Support SLA Analysis

## Overview
Which support queue contributes most to resolution SLA breaches? This project compares 600 simulated closed tickets across three teams, two priorities and three months.

![SLA performance preview](preview.png)

## Features
- Resolution SLA attainment, breach count and average elapsed resolution time.
- Team and priority filters with monthly and team comparisons.
- Reproducible CSV generation, SQLite queries and independent Python checks.

## Technology Stack
Python 3.10+, SQLite, HTML, CSS, JavaScript; no external packages.

## How to Run
Open `index.html` directly in a browser. Run `python analysis.py` for SQL results and validation. Run `node test.js` with Node 18+ for dashboard logic tests. `python build.py` regenerates the deterministic dataset and dashboard data.

## Data dictionary
| Field | Meaning |
|---|---|
| ticket_id | Unique synthetic ticket identifier |
| opened | Opening date (ISO format) |
| team | Assigned support queue |
| priority | High or Normal |
| resolution_hours | Elapsed hours until closure |
| target_hours | Illustrative resolution target: 4 or 24 hours |

## Methods and findings
A ticket meets SLA when resolution hours are less than or equal to its target. The denominator is closed tickets, not all incoming tickets. Overall 440/600 met SLA (73.33%); 160 breached. Mean resolution was 10.13 hours. Technical achieved 47.83% (99/207), Billing 84.29% (161/191), Accounts 89.11% (180/202). Technical accounted for 108 of 160 breaches (67.5%). Monthly cohorts use opening date. Compare priorities separately because their targets differ.

## Project Scope
All records are synthetic; Technical was deliberately simulated with longer relative resolution times. No production customer data, open tickets, business-hour calendars, pauses or first-response SLA are represented. Results demonstrate analysis rather than establish actual business performance.

## Skills Demonstrated
KPI definition, SQL aggregation, data validation, dashboard filtering, operational reporting and recommendations.
