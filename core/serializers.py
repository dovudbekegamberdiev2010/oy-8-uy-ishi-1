from rest_framework import serializers
from core.models import Musiqa

class MusiqaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Musiqa
        fields = ['id' , 'nomi' , 'ijrochi' , 'janr' , 'chiqarilgan_yil' , 'davomiyligi' , 'reyting' , 'plus_18']
