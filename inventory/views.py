from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy
from .models import Product

class ProductListView(PermissionRequiredMixin, ListView):
    model = Product
    permission_required = "inventory.view_product"

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(name__icontains=query)

        sort = self.request.GET.get('sort')
        if sort in ['name', '-name', 'price', '-price']:
            queryset = queryset.order_by(sort)

        return queryset

class ProductDetailView(PermissionRequiredMixin, DetailView):
    model = Product
    permission_required = "inventory.view_product"

class ProductCreateView(PermissionRequiredMixin, CreateView):
    model = Product
    fields = ["name", "description", "price", "quantity"]
    permission_required = "inventory.add_product"
    success_url = reverse_lazy("inventory:product_list")

class ProductUpdateView(PermissionRequiredMixin, UpdateView):
    model = Product
    fields = ["name", "description", "price", "quantity"]
    permission_required = "inventory.change_product"
    success_url = reverse_lazy("inventory:product_list")

class ProductDeleteView(PermissionRequiredMixin, DeleteView):
    model = Product
    permission_required = "inventory.delete_product"
    success_url = reverse_lazy("inventory:product_list")
