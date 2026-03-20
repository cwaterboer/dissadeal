def test_health_endpoint(client):
    response = client.get("/health/")
    assert response.status_code == 200


def test_admin_login_page(client):
    response = client.get("/admin/login/")
    assert response.status_code == 200


def test_openapi_schema_endpoint(client):
    response = client.get("/api/schema/")
    assert response.status_code == 200
