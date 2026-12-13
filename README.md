# Daily Job Application Assistant (Antigravity Scheduled Automation)

An AI-powered daily job application workflow built with **Google Antigravity Scheduled Automations**, **Python (`python-docx`)**, and **Browser Subagent** automation.

It searches LinkedIn Jobs daily for target roles (**SAP TM**, **SAP EWM**, **Business Analyst**, and **AI / Generative AI**), tailors a base `.docx` CV and cover letter for each matching posting, assists with **LinkedIn Easy Apply** submissions (pausing for human confirmation on custom screening questions, login, or verification), and maintains a daily report and cumulative application log.

---

## Architecture

```mermaid
flowchart LR
    A["Cron Schedule (09:00 Europe/Istanbul)"] --> B["Read applications_log.md & Base CV"]
    B --> C["Browser Subagent: Search LinkedIn Jobs"]
    C --> D["Filter New Matches (SAP TM / EWM / BA / AI)"]
    D --> E["Python (python-docx): Tailor CV & Cover Letter"]
    E --> F["LinkedIn Easy Apply (Human-in-the-loop for custom questions)"]
    F --> G["Update applications_log.md & daily_report.md"]
```

## Features

- **Scheduled Daily Execution:** Runs automatically every day at `09:00` (`CRON_TZ=Europe/Istanbul`) via an Antigravity `schedule` sidecar (`--reuse-conversation`).
- **Duplicate Prevention:** Checks `applications_log.md` before processing any job posting.
- **Role-Specific CV Tailoring (`scripts/tailor_cv.py`):** Clones a base `.docx` CV and updates the headline, profile summary, and core skills section to highlight relevant experience without altering formatting or fabricating facts.
- **Cover Letter Generation:** Creates a tailored Markdown cover letter per job posting using `templates/cover_letter_template.md`.
- **Safe LinkedIn Easy Apply Workflow:** Uses the browser subagent to upload the tailored `.docx` CV and fill standard fields, while pausing to ask the user whenever custom screening questions, login, or verification gates appear.
- **Daily Reporting:** Writes a dated `daily_report.md` and appends every processed role to `applications_log.md`.

## Project Structure

```text
job-application-automation/
├── README.md
├── requirements.txt
├── sidecar.example.json          # Sanitized Antigravity scheduled automation template
├── scripts/
│   └── tailor_cv.py              # Reusable python-docx CV tailoring utility
└── templates/
    ├── applications_log.md       # Application tracker table template
    └── cover_letter_template.md  # Cover letter template
```

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test CV tailoring locally:**
   ```bash
   python scripts/tailor_cv.py \
     --base-cv "path/to/Base_CV.docx" \
     --output "path/to/Tailored_CV.docx" \
     --headline "SAP EWM & TM Lead Consultant" \
     --profile "Your tailored profile summary..." \
     --skills "S/4 HANA Supply Chain for EWM & TM (...)"
   ```

3. **Configure Antigravity Scheduled Automation:**
   - Copy `sidecar.example.json` to `~/.gemini/config/sidecars/daily-job-application-assistant/sidecar.json`.
   - Replace the placeholder paths (`<USER>`, `<BASE_CV_PATH>`, `<OUTPUT_DIR>`) with your local paths.
   - Enable **`Daily Job Application Assistant`** in the Antigravity **Automations** dashboard.

---

## Türkçe Özet

Bu proje; **SAP TM**, **SAP EWM**, **Business Analyst** ve **AI / Generative AI** alanlarındaki iş ilanlarını her gün düzenli olarak taramak, mevcut `.docx` CV'yi ilana göre özelleştirmek, Cover Letter hazırlamak, LinkedIn Easy Apply başvurularında kullanıcı onayıyla ilerlemek ve günlük başvuru raporu tutmak için oluşturulmuş bir **Antigravity Zamanlanmış Otomasyon** sistemidir.

> **Not:** Kişisel CV dosyaları, iletişim bilgileri ve başvuru kayıtları güvenlik amacıyla `.gitignore` ile hariç tutulmuştur.
