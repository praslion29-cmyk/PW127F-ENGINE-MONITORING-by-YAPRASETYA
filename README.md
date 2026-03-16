# PW127F-ENGINE-MONITORING-by-YAPRASETYA
# PW127F Engine Health Monitoring

Aircraft Engine Health Monitoring Dashboard for PW127F Engine used on ATR 72-600 aircraft.

Created by: **Y.A. PRASETYA PUTRA**

---

## Overview

This application is a simple Aircraft Engine Health Monitoring dashboard designed to monitor the operational parameters of the **PW127F turboprop engine** installed on **ATR 72-600 aircraft**.

The system evaluates engine condition during three operational phases:

1. **Engine Start**
2. **Ground Idle (Condition Lever AUTO – Power Lever Ground Idle)**
3. **Flight Power (Condition Lever AUTO – Power Lever Notch)**

Each parameter is monitored against predefined operational limits and categorized into:

- 🟢 Normal
- 🟡 Approaching Limit
- 🔴 Over Limit

When abnormal conditions occur, the system automatically provides **maintenance recommendations**.

---

## Monitored Parameters

### 1. Engine Start

| Parameter | Limit |
|----------|------|
| ITT | Max 950°C |

---

### 2. Ground Idle

| Parameter | Limit |
|----------|------|
| Torque | < 6% |
| NP | < 71% |
| ITT | < 280°C |
| NH | < 80% |
| Oil Pressure | 40 – 60 psi |
| Oil Temperature | < 80°C |

---

### 3. Flight Power

| Parameter | Limit |
|----------|------|
| Torque | < 90% |
| NP | < 100% |
| ITT | < 740°C |
| NH | < 100.1% |
| NL | < 100.2% |
| Oil Pressure | 40 – 65 psi |
| Oil Temperature | < 80°C |

---

## Features

- Engine health monitoring dashboard
- Multi-cycle monitoring (up to 10 cycles or more)
- Automatic warning system
- Maintenance recommendations
- Aircraft information input
- Printable report
- Pratt & Whitney branding

---

## Required Software

- Python 3.9+
- Streamlit

---

## Installation

Install required libraries:

```bash
pip install -r requirements.txt
