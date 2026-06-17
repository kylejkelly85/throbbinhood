from crawlee.configuration import Configuration
from crawlee.crawlers import PlaywrightCrawler, HttpCrawler

class CrawlerFactory:
    @staticmethod
    def create_playwright_crawler(max_requests: int) -> PlaywrightCrawler:
        # Instantiate a configuration that explicitly ignores robots.txt
        config = Configuration(ignore_robots_txt=True)
        
        return PlaywrightCrawler(
            max_requests_per_crawl=max_requests,
            max_concurrency=10,  # Prevent spiking CPU or getting blocked
            min_concurrency=1,
            navigation_timeout_secs=60,  # Give slow servers breathing room
            request_handler_timeout_secs=60,
            config=config,  # Pass the config block here
            headless=True,
            browser_type='chromium',
            use_incognito_pages=False,
            browser_launch_options={
                'args': [
                   '--no-sandbox', 
                   '--disable-setuid-sandbox',
                   '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
                ]
            }
        )

    @staticmethod
    def create_http_crawler(max_requests: int) -> HttpCrawler:
        # Apply the same rule to your HTTP crawler so its requests also bypass robots.txt
        config = Configuration(ignore_robots_txt=True)
        
        return HttpCrawler(
            max_requests_per_crawl=max_requests,
            config=config  # Pass the config block here
        )