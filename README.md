# Healthcare Income & Spending Survey | Final Project

A complete Flask + MongoDB survey and Python analysis pipeline, designed for healthcare product-launch research. The form records age, gender, monthly income and five optional monthly expense categories. All monetary fields are **USD/month**. Age eligibility is 18–120. No personal names are collected.

## Project contents
- `app.py`, `templates/`, `static/`: responsive Flask survey with server-side validation and confirmation messages.
- `models.py`: `User` dataclass with validation and CSV serialization.
- `export_csv.py`: iterates through MongoDB participants and exports records to CSV.
- `notebooks/analysis.ipynb`: loads exported CSV, cleans data, creates age-income and gender-expense charts, saves presentation-ready PNG files, and summarizes findings.
- `tests/`: basic Flask and validation tests.
- `deploy/`: sample systemd and Nginx configuration for AWS EC2.
- `.env.example`: environment variable template. Never commit `.env` or real survey data.

## Local setup
1. Install Python 3.10+ and MongoDB Community Server, or create a MongoDB Atlas database with an allowed network connection.
2. Extract ZIP, open a terminal in the `health_survey` folder, and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   cp .env.example .env       # Windows PowerShell: Copy-Item .env.example .env
   ```
3. Edit `.env` with your real `MONGO_URI`, `MONGO_DB`, and a strong random `SECRET_KEY`. For local MongoDB, start the MongoDB service before launching Flask.
4. Start the survey: `python app.py`; open http://127.0.0.1:5000 and submit a few **consented** test records.
5. Export: `python export_csv.py --output survey_data.csv`.
6. Open notebook: `jupyter lab notebooks/analysis.ipynb`; execute all cells. The notebook expects `survey_data.csv` in the project root and saves two PNG charts to `charts/`.
7. Run tests: `pytest -q`.

## What the charts mean
- **Age vs income:** mean monthly income by age, sorted descending, with sample size shown. Small groups can be misleading; the notebook labels counts.
- **Gender spending:** total spending by gender and category, with zero values for unselected categories. Totals depend on group size; a second per-person average chart provides a fairer comparison.
- Data are observational, not representative; no causal conclusions should be drawn. Do not claim results until actual responses are collected.

## AWS EC2 deployment (manual; not pre-deployed)
1. Launch an Ubuntu 24.04 LTS EC2 instance, configure an SSH key and security group: SSH 22 restricted to your IP, HTTP 80 and HTTPS 443 public. Prefer an Elastic IP and DNS name. Costs may apply.
2. Connect using SSH, install `python3-venv`, `python3-pip`, `nginx`, and `git` with `sudo apt update && sudo apt install -y python3-venv python3-pip nginx git`.
3. Transfer/extract the project into `/home/ubuntu/health_survey`; create `.venv`, install requirements, and create `.env` with `MONGO_URI` pointing to MongoDB Atlas (TLS enabled) or a securely hosted MongoDB. Restrict Atlas network access to the server egress IP; do not expose MongoDB port 27017 publicly. `chmod 600 .env`.
4. Copy `deploy/health-survey.service` to `/etc/systemd/system/health-survey.service`; run `sudo systemctl daemon-reload && sudo systemctl enable --now health-survey` and inspect `sudo journalctl -u health-survey -n 50`.
5. Replace `YOUR_DOMAIN_OR_PUBLIC_IP` in `deploy/nginx.conf`, copy it to `/etc/nginx/sites-available/health-survey`, symlink it in `/etc/nginx/sites-enabled/`, test with `sudo nginx -t`, and reload with `sudo systemctl reload nginx`.
6. Point DNS to the EC2 IP; configure TLS with Certbot (`sudo apt install certbot python3-certbot-nginx && sudo certbot --nginx -d yourdomain.example`). Use HTTPS for any real responses.
   
7. Visit `https://yourdomain.example/health`, then test a consented form submission and verify it exists in MongoDB. Monitor logs and configure backups, access controls, updates, and retention rules before production collection.
   
## AWS Deployment Status and Submission Note: 

I attempted to deploy my Healthcare Income and Expenditure Survey application on Amazon Web Services (AWS), as required by the assignment. Unfortunately, I encountered a technical difficulty during AWS account registration. The SMS verification code required to complete my account activation was not delivered to my registered phone number.

I contacted AWS Support and submitted a support request to resolve the issue. However, the verification problem remained unresolved before the assignment submission deadline, preventing me from completing the AWS deployment.

As an alternative submission method permitted by the assignment instructions, I uploaded my project files to GitHub. The repository includes the Flask application, MongoDB integration code, Python data processing scripts, Jupyter Notebook, exported visualizations, project documentation, and AWS deployment configuration files.

Although AWS hosting remains incomplete, deployment instructions and configuration files are included to support future deployment once my AWS account verification issue is resolved.
GitHub Repository:
https://github.com/cynthia-ugwuzor/healthcare-income-expenditure-survey

## Privacy, security and limitations
This is an academic prototype, not a production-grade healthcare-data platform. Obtain informed consent, publish a privacy notice, define retention/deletion policy, restrict database access, use TLS, apply CSRF protection and rate limiting before public deployment, and do not collect medical diagnoses or identifiers. Survey results and charts are not fabricated. If the CSV is empty, the notebook displays an explanatory message instead of generating misleading charts.

## Submission checklist
- [x] Flask form with expense checkboxes and amounts
- [x] MongoDB persistence
- [x] Python `User` class and CSV loop
- [x] Jupyter notebook and chart export code
- [x] EC2 deployment files and instructions
- [ ] Live AWS deployment and URL (requires student AWS account)
- [ ] Actual participant data and resulting charts (requires consented submissions)
