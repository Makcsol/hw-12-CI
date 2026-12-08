from app import app

def test_product_status():
  client = app.test_client()
  responce = client.get("api/products")
  assert responce.status_code == 200
