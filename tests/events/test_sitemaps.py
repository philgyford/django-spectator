from django.contrib.sitemaps import views as sitemaps_views
from django.test import Client, TestCase
from django.test.utils import override_settings
from django.urls import include, path

from spectator.events.factories import GigEventFactory, MovieFactory, VenueFactory
from spectator.events.sitemaps import EventSitemap, VenueSitemap, WorkSitemap

sitemaps = {
    "events": EventSitemap,
    "venues": VenueSitemap,
    "works": WorkSitemap,
}

urlpatterns = [
    path("spectator/", include("spectator.core.urls")),
    path("sitemap.xml", sitemaps_views.index, {"sitemaps": sitemaps}),
    path(
        "sitemap-<slug:section>.xml",
        sitemaps_views.sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]


@override_settings(ROOT_URLCONF=__name__)
class SitemapsTestCase(TestCase):
    def test_overall_sitemap(self):
        response = Client().get("/sitemap.xml")
        self.assertContains(
            response,
            (
                "<sitemap><loc>http://example.com/sitemap-events.xml</loc></sitemap>"
                "<sitemap><loc>http://example.com/sitemap-venues.xml</loc></sitemap>"
                "<sitemap><loc>http://example.com/sitemap-works.xml</loc></sitemap>"
            ),
            status_code=200,
        )

    def test_event_sitemap(self):
        event = GigEventFactory()
        response = Client().get("/sitemap-events.xml")
        self.assertContains(
            response,
            f"<loc>http://example.com/spectator/events/{event.slug}/</loc>",
            status_code=200,
        )

    def test_venue_sitemap(self):
        venue = VenueFactory()
        response = Client().get("/sitemap-venues.xml")
        self.assertContains(
            response,
            f"<loc>http://example.com/spectator/events/venues/{venue.slug}/</loc>",
            status_code=200,
        )

    def test_work_sitemap(self):
        work = MovieFactory()
        response = Client().get("/sitemap-works.xml")
        self.assertContains(
            response,
            f"<loc>http://example.com/spectator/events/movies/{work.slug}/</loc>",
            status_code=200,
        )
