from django.db import models
from django.db.models.deletion import CASCADE

class Customer(models.Model):
    c_phone = models.IntegerField(max_length=10)
    c_fname = models.CharField(max_length=50)
    c_lname = models.CharField(max_length=50)
    c_address = models.TextField(max_length=100)
    create = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.c_phone


class Item(models.Model):
    i_name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.i_name

class Product(models.Model):
    p_name = models.CharField(max_length=128)
    p_price = models.FloatField(default=0)
    p_descp = models.CharField(max_length=128 ,default='NULL')
    
    def __str__(self):
        return self.p_name


class ProductItem(models.Model):
    UNITS =(
        ('g','g'),
        ('l','liters'),
        ("#","#"),
    )
    
    product = models.Foreignkey(Product, on_delete=CASCADE)
    Item = models.ForeignKey(Item, on_delete=CASCADE)
    unit =models.CharField(max_length=128 , choices=UNITS)
    quantity = models.FloatField(default=0)
    
    def __str__(self):
        return self.Item.i_name 


class Order(models.Model):
    DELIVERY_CHOICES = {
        ('pick-up','pick-up'),
        ('home-delivery','home-delivery'),
    }
    customer = models.ForeignKey(Customer,on_delete=CASCADE)
    order_amount = models.FloatField(default=0)
    order_Date = models.DateField(auto_now_add=True)
    delivery_mode = models.CharField(max_length=128,choices=DELIVERY_CHOICES)
    feedback = models.TextField(max_length=256 ,default='NULL')
    
    def __str__(self):
        return self.customer.c_phone

class OrderList(models.Model):
    order = models.ForeignKey(Order,on_delete=CASCADE)
    product = models.Foreignkey(Product,on_delete=CASCADE)
    ol_unit =models.IntegerField(default=1)
    ol_cost=models.FloatField(default=0)
    ol_exp_date =models.DateField()
    created = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.product.p_name

class Homedelivery(models.Model):
    hd_address =models.TextField(max_length=128)
    hd_date =models.DateField(auto_now_add=False ,auto_now=False)
    hd_time =models.TimeField(auto_now=False ,auto_now_add=False)
    hd_instruction =models.CharField(max_length=256 , default='NULL')
    order = models.ForeignKey(Order , on_delete=CASCADE)
    

class Discount(models.Model):
    d_name=models.CharField(max_length=128)
    d_percent = models.FloatField(default =0)
    
    def __str__(self):
        return self.d_name


class Bill(models.Model):
    bill_date = models.DateField(auto_now=True)
    order =models.ForeignKey(Order , on_delete =CASCADE)
    extra_charge = models.FloatField(default =0)
    bill_amount = models.FloatField(default =0)
    discount = models.ForeignKey(Discount ,on_delete=CASCADE)
    bill_discount = models.FloatField(default =0)
    balance =models.FloatField(default =0)
    pay_mode = models.CharField(max_length=128)
    

class Supplier(models.Model):
    s_name = models.CharField(max_length=128)
    s_phone =models.IntegerField(max_length=10)
    s_address =models.TextField(max_length=256)
    
    def __str__(self):
        return self.s_name
    
class Invoice(models.Model):
    supplier = models.Foreignkey(Supplier ,on_delete =CASCADE)
    order_date =models.DateField(auto_now=True)
    receive_date = models.DateField()
    invoice_amount = models.FloatField(default=0)
    invoice_num = models.CharField(max_length=128)
    invoice_status = models.CharField(max_length=128, default = 'pending')
    
    def __str__(self):
        return self.supplier.s_name