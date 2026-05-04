在DoneDeal页面点击 "Saved Ads", 进入页面

在页面F12, Inspect, Network

找到 `all?offset=0&limit=10` (对应URL `/ddapi/v1/users/savedads/all?offset=0&limit=10`)

找到 `Header -> Request Headers -> Authorization`

复制 `Bear ` 之后的 token 并粘贴到 `/token` 中

执行 `uv run main.py`