from crawlee.configuration import Configuration
from crawlee.crawlers import PlaywrightCrawler, HttpCrawler

class CrawlerFactory:
    @staticmethod
    def create_playwright_crawler(max_requests: int) -> PlaywrightCrawler:
        # Initialize a default configuration
        config = Configuration()
        # Set the property directly on the instance
        config.ignore_robots_txt = True
        
        return PlaywrightCrawler(
            max_requests_per_crawl=max_requests,
            config=config,
            headless=True,
            browser_type='chromium',
            use_incognito_pages=False,
            browser_launch_options={
                'args': ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage'],
                'chromium_sandbox': False
            }
        )

    @staticmethod
    def create_http_crawler(max_requests: int) -> HttpCrawler:
        config = Configuration()
        config.ignore_robots_txt = True
        
        return HttpCrawler(
            max_requests_per_crawl=max_requests,
            config=config
        )