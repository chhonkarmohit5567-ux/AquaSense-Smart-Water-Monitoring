# 01. Planning and Problem Identification (Milestone I)

## 1. Problem Identification
Large institutional campuses such as Bennett University operate complex water distribution networks across academic blocks, residential hostels, cafeterias, and landscaped gardens. Conventional monthly manual meter readings fail to detect:
- Silent underground pipeline leaks and corroded joints.
- Continuous night-time valve seepage and overhead tank overflows (1:00 AM – 4:00 AM).
- Unnecessary electricity consumption from continuous groundwater pumping.

Industry benchmarks show **15% to 25%** of institutional water supply is lost to unmonitored leaks before manual billing cycles flag anomalies.

## 2. Project Objectives
1. **Zone-Wise Telemetry Monitoring:** Track hourly water flow rate (Liters/Hour) and pipeline pressure (Bar) across 5 distinct campus zones.
2. **Automated Dual-Rule Leak Detection:** Combine statistical Z-Score outlier detection with Minimum Night Flow (MNF) analysis to isolate leaks within 1 hour of onset.
3. **UN SDG-6 Sustainability Quantification:** Convert prevented water loss into pumping electricity saved (`0.45 kWh/kL`), avoided $CO_2$ emissions (`0.82 kg/kWh`), and operational INR savings.

## 3. UN Sustainable Development Goals Alignment
- **Primary — UN SDG 6 (Clean Water and Sanitation), Target 6.4:** Substantially increase water-use efficiency across all sectors and ensure sustainable freshwater withdrawals.
- **Secondary — UN SDG 12 (Responsible Consumption and Production):** Minimize resource wastage through data-driven infrastructure monitoring.

## 4. Project Execution Timeline
- **Milestone I (Problem Identification & Proposal):** Problem scoping, SDG-6 mapping, and literature review.
- **Milestone II (Design & Core Analytics):** Data schema design, dual-rule Z-Score + MNF detection algorithm, and prototype testing.
- **Milestone III (Full Implementation & Submission):** Interactive Streamlit dashboard, CSV ingestion module, testing validation, final report, PPT, demo video, and LinkedIn dissemination.
