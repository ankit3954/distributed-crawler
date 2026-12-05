import scrapy

class BooksSpider(scrapy.Spider):

    name = "books"
    allowed_domains = ["books.toscrape.com"]

    start_urls = [
        "https://books.toscrape.com/"
    ]

    def parse(self, response):

        books = response.css("article.product_pod")

        print("Total books found:", len(books))

        for book in books:
            yield {
                "title": book.css("h3 a::attr(title)").get(),
                "price": book.css(".price_color::text").get(),
                "availability": " ".join(
                    book.css(".availability::text").getall()
                ).strip(),
                "url": response.urljoin(
                    book.css("h3 a::attr(href)").get()
                )
            }

        next_page = response.css(
            "li.next a::attr(href)"
        ).get()

        if next_page:
            yield response.follow(
                next_page,
                callback=self.parse
            )
