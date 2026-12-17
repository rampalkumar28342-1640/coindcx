```python
import requests

url = "https://api.coindcx.com/exchange/ticker"

try:
    response = requests.get(url)
    data = response.json()

    target_coin = "BTCINR"
    for coin in data:
        if coin['market'] == target_coin:
            price = float(coin['last_price'])
            print(f"{target_coin} की मौजूदा कीमत है: {price}")

            if price < 5000000:
                print("खरीदने का अच्छा मौका हो सकता है!")
            break
except Exception as e:
    print(f"Error fetching data: {e}")
```
