import requests


class ProjectsApi:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.headers = {"Content-Type": "application/json"}

    def authorize(self, login: str, password: str):
        creds = {"login": login, "password": password}
        comp_res = requests.post(
            f"{self.base_url}/api-v2/auth/companies", json=creds
        )
        comp_res.raise_for_status()
        company_id = comp_res.json()["content"][0]["id"]

        key_payload = {
            "login": login,
            "password": password,
            "companyId": company_id
        }

        # Проверяем, есть ли уже созданные ключи, чтобы не плодить новые
        existing_keys_res = requests.post(
            f"{self.base_url}/api-v2/auth/keys/get", json=key_payload
        )
        existing_keys = existing_keys_res.json()

        if existing_keys:
            token = existing_keys[0]["key"]
        else:
            key_res = requests.post(
                f"{self.base_url}/api-v2/auth/keys", json=key_payload
            )
            key_res.raise_for_status()
            token = key_res.json()["key"]

        self.headers["Authorization"] = f"Bearer {token}"

    def create_project(self, payload: dict):
        url = f"{self.base_url}/api-v2/projects"
        return requests.post(url, json=payload, headers=self.headers)

    def get_project_by_id(self, project_id: str):
        url = f"{self.base_url}/api-v2/projects/{project_id}"
        return requests.get(url, headers=self.headers)

    def update_project(self, project_id: str, payload: dict):
        url = f"{self.base_url}/api-v2/projects/{project_id}"
        return requests.put(url, json=payload, headers=self.headers)
