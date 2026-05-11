from apscheduler.schedulers.blocking import BlockingScheduler

from app import create_app
from app.services.powerbi import is_powerbi_configured, refresh_powerbi_dataset


def refresh_powerbi_job():
    app = create_app()
    with app.app_context():
        if not is_powerbi_configured(app.config):
            print("Power BI refresh skipped: credentials are not configured.")
            return
        result = refresh_powerbi_dataset(app.config)
        print(f"Power BI refresh submitted: {result}")


def main():
    app = create_app()
    if not app.config["SCHEDULER_ENABLED"]:
        print("Scheduler is disabled.")
        return

    scheduler = BlockingScheduler(timezone="UTC")
    scheduler.add_job(refresh_powerbi_job, "cron", hour=6, minute=0, id="daily_powerbi_refresh")
    print("Scheduler started. Daily Power BI refresh is set for 06:00 UTC.")
    scheduler.start()


if __name__ == "__main__":
    main()
