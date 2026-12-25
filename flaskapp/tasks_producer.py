import json
import random
import time
import uuid
import requests
from faker import Faker
from faker.providers import BaseProvider
import config


class TaskProvider(BaseProvider):
    def task_priority(self):
        severity_levels = ["Low", "Moderate", "Major", "Critical"]
        return severity_levels[random.randint(0, len(severity_levels) - 1)]


fakeTasks = Faker("en_US")
fakeTasks.seed_instance(0)
fakeTasks.add_provider(TaskProvider)


def produce_task(batchid, taskid):
    return {
        "batchid": batchid,
        "id": taskid,
        "owner": fakeTasks.unique.name(),
        "priority": fakeTasks.task_priority(),
    }


def send_webhook(msg):
    try:
        resp = requests.post(
            config.WEBHOOK_RECEIVER_URL,
            data=json.dumps(msg, sort_keys=True, default=str),
            headers={"Content-Type": "application/json"},
            timeout=1.0,
        )
        resp.raise_for_status()
    except requests.RequestException:
        return None
    return resp.status_code


def produce_bunch_tasks():
    n = random.randint(config.MIN_NBR_TASKS, config.MAX_NBR_TASKS)
    batchid = str(uuid.uuid4())
    for i in range(n):
        msg = produce_task(batchid, i)
        resp = send_webhook(msg)
        time.sleep(config.WAIT_TIME)
        yield resp, n, msg
