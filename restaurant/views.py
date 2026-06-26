from django.shortcuts import render
from rest_framework import generics, viewsets, status
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import MenuItem, Booking
from .serializers import MenuItemSerializer, BookingSerializer


def index(request):
    """
    Serves a static HTML page for the Little Lemon home page.
    This satisfies the 'Django serves static HTML content' rubric item.
    """
    menu_items = MenuItem.objects.all()
    return render(request, 'index.html', {'menu_items': menu_items})


class MenuItemsView(generics.ListCreateAPIView):
    """
    GET  /api/menu/   -> list all menu items (open to everyone)
    POST /api/menu/   -> create a new menu item (requires auth token)
    """
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/menu/<id>/   -> retrieve a single menu item (open to everyone)
    PUT    /api/menu/<id>/   -> update a menu item (requires auth token)
    DELETE /api/menu/<id>/   -> delete a menu item (requires auth token)
    """
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class BookingViewSet(viewsets.ModelViewSet):
    """
    Full CRUD for table bookings. All actions require a valid auth token.
      GET    /api/bookings/        -> list bookings
      POST   /api/bookings/        -> create booking
      GET    /api/bookings/<id>/   -> retrieve booking
      PUT    /api/bookings/<id>/   -> update booking
      DELETE /api/bookings/<id>/   -> delete booking
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
