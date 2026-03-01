from rest_framework import serializers

class BuyCoffeeSerializer(serializers.Serializer):
    drink_name = serializers.CharField(max_length=100)
    price = serializers.IntegerField(min_value=1)
