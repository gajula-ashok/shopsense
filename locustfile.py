from locust import HttpUser, task, between


class ShopSense(HttpUser):
    wait_time = between(1, 2)

    @task(2)
    def get_executive(self):
        self.client.get("/executive")

    @task(1)
    def get_system_status(self):
        self.client.get("/system-status")
