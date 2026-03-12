from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        return ["salon:home", "salon:services", "salon:gallery", "salon:booking", "salon:about", "salon:contact", "salon:testimonials"]

    def location(self, item):
        return reverse(item)


class HomeSitemap(StaticViewSitemap):
    priority = 1.0
    changefreq = "daily"

    def items(self):
        return ["salon:home"]
