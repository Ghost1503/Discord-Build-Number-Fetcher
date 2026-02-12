import tls_client
import re
import logger


CHROME_VERSION = 144
SEC_CH_UA = '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"' # chrome_144
USER_AGENT = f'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{CHROME_VERSION}.0.0.0 Safari/537.36'

class Build_number:
    def __init__(self) -> None:
        self.session = tls_client.Session(client_identifier="chrome_120", random_tls_extension_order=True)
        self.session.headers = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/json',
            'origin': 'https://discord.com',
            'priority': 'u=1, i',
            'referer': 'https://discord.com/login',
            'sec-ch-ua': SEC_CH_UA,
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': USER_AGENT,
            'x-debug-options': 'bugReporterEnabled',
            'x-discord-locale': 'en-US',
            'x-discord-timezone': 'America/Chicago',
        }

    def extract_js_assets(self):
        r = self.session.get("https://discord.com/login")
        return re.findall(r'<script[^>]+src="([^"]+)"', r.text)

    def get_build_number(self):
        try:
            assets = self.extract_js_assets()
            for asset in assets:
                if not asset.endswith(".js"):
                    continue

                url = f"https://discord.com{asset}"
                js = self.session.get(url).text

                match = re.search(r'YA\("buildNumber","(\d+)"\)', js)
                if match:
                    build_number = match.group(1)
                    logger.success(f"Successfully Fetched Build Number", build_number=build_number)
                    return build_number

                match = re.search(r'buildNumber:"(\d+)"', js)
                if match:
                    build_number = match.group(1)
                    logger.success(f"Successfully Fetched Build Number", build_number=build_number)
                    return build_number

            logger.error(f"Failed to Fetch Build Number", error="No build number found")
            return None
        except Exception as e:
            logger.error(f"Failed to Fetch Build Number", error=e)
            return None

if __name__ == "__main__":
    build_number = Build_number().get_build_number()
    print(build_number)