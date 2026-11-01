from django.contrib.sitemaps import views as sitemaps_views
from django.test import Client, TestCase
from django.test.utils import override_settings
from django.urls import include, path

from spectator.reading.factories import PublicationFactory, PublicationSeriesFactory
from spectator.reading.sitemaps import PublicationSeriesSitemap, PublicationSitemap

sitemaps = {
    "publications": PublicationSitemap,
    "publicationseries": PublicationSeriesSitemap,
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
                "<sitemap><loc>http://example.com/sitemap-publications.xml</loc></sitemap>"
                "<sitemap><loc>http://example.com/sitemap-publicationseries.xml</loc></sitemap>"
            ),
            status_code=200,
        )

    def test_publications_sitemap(self):
        pub = PublicationFactory()
        response = Client().get("/sitemap-publications.xml")
        self.assertContains(
            response,
            f"<loc>http://example.com/spectator/reading/publications/{pub.slug}/</loc>",
            status_code=200,
        )

    def test_publicationseries_sitemap(self):
        series = PublicationSeriesFactory()
        response = Client().get("/sitemap-publicationseries.xml")
        self.assertContains(
            response,
            f"<loc>http://example.com/spectator/reading/series/{series.slug}/</loc>",
            status_code=200,
        )
