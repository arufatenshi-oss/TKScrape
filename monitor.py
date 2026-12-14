import time
import requests

URL = (
    "https://shop.celebratix.io/proxy/api/v2/consumers/Resale/tickets/2ae8sf"  # Replace with the exact URL from your cURL
)

headers = {
    "accept": "application/json",
    "accept-language": "en-US,en;q=0.9,nl;q=0.8",
    "baggage": "sentry-environment=production,sentry-release=2.154.5%2B7014a03,sentry-public_key=030c45e44c5f539a571351a7aa4bca3e,sentry-trace_id=4cc2a8dfcd0b4c898498491362c4bfc5,sentry-org_id=4506139905490944,sentry-sampled=false,sentry-sample_rand=0.7437361906763749,sentry-sample_rate=0.1",
    "content-type": "application/json",
    "cookie": (
        "X-Celebratix-WR-Token=eyJlIjoiZV9yM2R2dCIsInUiOiJkZTExOTcwYS1jMDViLTQyMmUtYjdhZi0zNWQwNTIxYTBiYjYiLCJleHAiOjE3OTcyNDY5MTEzMzIsInQiOjg5LCJzIjoiYSJ9.aBiGu8IeMZeN22C4DLGUK2HknIOhNF/gAQClRRpc6vo=; "
        "X-Celebratix-WR-Event=eyJ2IjoiZGUxMTk3MGEtYzA1Yi00MjJlLWI3YWYtMzVkMDUyMWEwYmI2IiwiZSI6ImVfcjNkdnQiLCJjIjoidjRhZ2EiLCJ0cyI6MTc5NzI0NjgyMTQ1OX0=.Dl+qDAQrW11tPKN8o2NFAZqJMgLgLH8XdmuSdzXakWc=; "
        "visit=eyJ2IjoiZGUxMTk3MGEtYzA1Yi00MjJlLWI3YWYtMzVkMDUyMWEwYmI2IiwidHMiOjE3OTcyNDY4MjEyNTR9; "
        "vsig=xOBnl3Uun0CIMUjMi2sRFsOE9OUXKOjL3jbUTzEZ+tc=; "
        "datadome=P~sBUCRm4HS7b7vOgr1yDvPYBRpFtn5zi9l0hA0nV3~Mxp2YXbn6GmHJFSb8EWcNj0ORm_w276YAq56f0DEvYN2BAHWG8aK_I9k0ZVkfuIwN6dv9p9bViXA8Cyu9dPA4; "
        "cf_clearance=CpEZMcDK_-fsWb1oxPOJ_uWIzZ5rPMiFDm5x75ekQSxVXhnkYNIhYaScvCzxBu24NrX9ZdIPJVEu4cJvoGvSXaeKkQMg8PKJeXE3tbqwRryehJNi8TJj7pnJWPhDMdtMxFBYtk5cCswRisPyhhPR-3DpNUG3pq5ITPu565ydpCg1Tm36JVN8qt4Pw0c500OE9V9OeLGHL52jkfEBOno9zEZBd7o40pPd9xPFWY71Li5tw3Iqpp6Kapbbd-Rl0yKVvt7fakn1YsTV7MjSjsVqobbrQsVAsEKXMxMdK6W2ALUbw3AFP7bCV35fkpbjwK21H-Wsq9ZTXJ1hGNLaz5CEghe8LQMBPB2bfKmLurWuOyRCq-ESKqHU4En7xC8DGPFC97npbPB0NCmBBy-GbBxYiypPJs3ePhrPwxkxg-c-BPE4pTnIOn2WkpIXOxr9rKYvWqzu7grLUEHTbx44pn45NidB2bOCxHy2XNc13BI1qww2toKrS1xjAz-y1Lk5sDIcMpwpV-ALnGzB1b2BOr_De1zwu3HvZIJZyHFlRzSNG6Nv9HlhAr4mAmM7YL7qYx3KrBjlEYBuHTKSG6sOoqRyDhfHowqrEVGkSmcQEQ1QLr6KKoMnWYAX7Uut8XvAuTKxeWOPskgKTaibJ6TQ3n8XjNCjIEy-ko-I09vLllCODZE7FitqQnnCWD3L6Xh5UPE2lkT1x7PGtLRhlirjmnuHZL6JBPmGZtonXq-dB992eXgH04GTNgw0lw6rRp9W-Pll0LvrXzUlsbQx5vWTwKvwKtfg8ruGckIMR0dQH5OmhGR1CFzJY9pLoCyjYido-uCWk9bkNtHP3M24FbBReyabYP0QdP7XZ3JYUx238ExVPzb2tN6JxV-86T45id18LWftRGg7sJbZI0WTuvWW0gMYYSQRk_3Ye1nzwygf5hE; "
        "__cf_bm=F4tVc_WaariXhAAK8zpouIAmRnz65cKtNYTPsVvT0xQ-1797246827.3030255-1.0.1.1-x2L4v3WocfWarEfn1m7H67AUH7pziUMrbDgvCFkT97OZ_ky_UVnZEtcK4qIZTNtspSyelmu3VcSehB3.7IqGle2iJt8pqlOVyH7EwybvWb9GXdcHWZx9nOGxmfKGkTtm; "
        "wr_resale=1797247129.rs6dRqGDAtlo9LlorRg1a4icN5PzUL9K0OmvZQ0XL+U="
    ),
    "if-modified-since": "Mon, 14 Dec 2026 11:13:55 GMT",
    "origin": "https://liquicity.com",
    "priority": "u=1, i",
    "referer": "https://liquicity.com/",
    "sec-ch-ua": '"Microsoft Edge";v="159", "Not/A)Brand";v="8", "Chromium";v="159"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "sec-fetch-storage-access": "active",
    "sentry-trace": "4cc2a8dfcd0b4c898498491362c4bfc5-85e4900774e5ebf5-0",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36 Edg/159.0.0.0",
    "x-celebratix-app-id": "widget:2.154.5+7014a03",
    "x-datadome-clientid": ".keep",
}


def check_tickets():
    try:
        response = requests.get(URL, headers=headers, timeout=10)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            # This prints the raw data so we can confirm it's working
            print(response.text[:1000])
        else:
            print("Request blocked or failed.")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    check_tickets()

time.sleep(10_)
