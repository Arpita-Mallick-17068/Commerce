from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("create", views.create_listings, name="create_listings"),
    path ("watchlist",views.watchlist,name="watchlist"),
    path ("watchlist/<int:listing_id>/toggle",views.toggle_watchlist,name="toggle_watchlist"),  
    path ("listing/<int:listing_id>/bidding",views.bidding,name="bidding"),
    path("listing/<int:listing_id>/",views.listing,name="listing"),
    path("listing/<int:listing_id>/close/",views.close_auction,name="close_auction")
]
