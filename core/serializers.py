from rest_framework import serializers
from .models import Car , IshlabChiqaruvchi
from datetime import datetime

class IshlabChiqaruvchiSmallSerializer(serializers.ModelSerializer):
    class Meta:
        model = IshlabChiqaruvchi
        fields = ['id' , 'nomi',"davlat" , 'email']

class CarSerializer(serializers.ModelSerializer):

    modeli = serializers.CharField(min_length = 3 , max_length = 200 , help_text = True)
    yoshi = serializers.SerializerMethodField()
    toliq_nomi = serializers.SerializerMethodField()
    premium = serializers.SerializerMethodField()
    eski_avtomobil = serializers.SerializerMethodField()

    ishlab_chiqaruvchi = IshlabChiqaruvchiSmallSerializer(read_only = True)
    ishlab_chiqaruvchi_email = serializers.SlugRelatedField(
        queryset = IshlabChiqaruvchi.objects.all() , source = 'ishlab_chiqaruvchi' , slug_field = "email"
    )

    class Meta:
        model = Car
        fields = ['id' , 'modeli' , 'markasi' , 'narxi' , 'ishlab_chiqarilgan_yili' , 'yurgan_masofasi' , 'yoqilgi_turi' , 'izohi' , 'yaratilgan_vaqti' , 'yoshi' , 'ishlab_chiqaruvchi_email' , 'ishlab_chiqaruvchi' , "toliq_nomi" , "eski_avtomobil" , "premium" , "eski_avtomobil"]

        

        read_only_fields = ['id' , 'yaratilgan_vaqti']
        extra_kwargs = {
            'izohi' : {'required':False,
                       'allow_blank':True,
                       'write_only':True

            }
        }
    def get_yoshi(self , obj):
        joriy_yil = datetime.now().year
        return joriy_yil - obj.ishlab_chiqarilgan_yili
 
    def get_toliq_nomi(self , obj):
        return f"{obj.markasi} {obj.modeli}"

    def get_premium(self , obj):
        return obj.narxi >= 50000

    def get_eski_avtomobil(self , obj):
        joriy_yil = datetime.now().year
        yoshi = joriy_yil - obj.ishlab_chiqarilgan_yili
        return yoshi > 15



    def create(self, validated_data):
        validated_data['modeli'] = str(validated_data['modeli']).strip()
        validated_data['markasi'] = str(validated_data['markasi']).capitalize()
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        validated_data['modeli'] = str(validated_data['modeli']).strip()
        validated_data['markasi'] = str(validated_data['markasi']).capitalize()
        return super().update(instance, validated_data)

    def validate_modeli(self , modeli:str):
        sozlar = ["Test" , "Demo" , "Sample"]
        for i in sozlar:
            if modeli.startswith(i):
                raise serializers.ValidationError("Avtomobil modeli Test, Demo yoki Sample bilan boshlanishi mumkin emas.")
        return modeli

    def validate_markasi(self , markasi:str):
        sozlar = ['Chevrolet' , 'Kia' , 'Hyundai' , 'Toyota' , 'BMW']
        if markasi not in sozlar:
            raise serializers.ValidationError("Marka hato kiritilgan")
        return markasi

    def validate_narxi(self , narxi: int):
        if str(narxi).endswith("999.00"):
            raise serializers.ValidationError("Narxi 999 bilan tugashi mumkin emas")
        return narxi

    
    def validate(self , data):
        ishlab_chiqarilgan_yili : int = data['ishlab_chiqarilgan_yili']
        yurgan_masofasi = data['yurgan_masofasi']
        narxi = data['narxi']
        markasi = data['markasi']


        if ishlab_chiqarilgan_yili>=2024:
            if yurgan_masofasi>50000:
                raise serializers.ValidationError("agar yili 2024dan katta bulsa yurgan masofasi 50000 dan oshmasligi kerak")

        if narxi>100000:
            if ishlab_chiqarilgan_yili<2005:
                raise serializers.ValidationError("agar narxi 100000 dan baland bulsa aftomobil 2005-yildan eski bulishi mumkin emas")


        if markasi=="BMW":
            if narxi<30000:
                raise serializers.ValidationError("bmw markali avtomobillar 30000 dan arzon bulishi mumkin emas")
        return data



    

class IshlabChiqaruvchiSerializer(serializers.ModelSerializer):
    class Meta:
        model = IshlabChiqaruvchi
        fields = [ 'nomi' , 'davlat' , 'email']
        






    # id = serializers.IntegerField(read_only = True)
    # modeli = serializers.CharField(min_length=2, max_length=50)
    # markasi = serializers.CharField(max_length=30)
    # narxi = serializers.DecimalField(max_digits=19, decimal_places=2 , min_value=1000, max_value=1000000)
    # ishlab_chiqarilgan_yili = serializers.IntegerField(min_value=1990, max_value=2026)
    # yurgan_masofasi = serializers.DecimalField(max_digits=10, decimal_places=2 , min_value=0, max_value=1000000)
    # yoqilgi_turi = serializers.CharField(max_length=20)
    # izohi = serializers.CharField(write_only=True, required=False, allow_blank=True)
    # yaratilgan_vaqti = serializers.DateTimeField(read_only=True)

    # def create(self , validated_data):
    #     return Car.objects.create(**validated_data)

    # def update(self , instance , validated_data):
    #     instance.modeli = validated_data.get('modeli', instance.modeli)
    #     instance.markasi = validated_data.get('markasi', instance.markasi)
    #     instance.narxi = validated_data.get('narxi', instance.narxi)
    #     instance.ishlab_chiqarilgan_yili = validated_data.get('ishlab_chiqarilgan_yili', instance.ishlab_chiqarilgan_yili)
    #     instance.yurgan_masofasi = validated_data.get('yurgan_masofasi', instance.yurgan_masofasi)
    #     instance.yoqilgi_turi = validated_data.get('yoqilgi_turi', instance.yoqilgi_turi)
    #     instance.izohi = validated_data.get('izohi', instance.izohi)

    #     instance.save()
    #     return instance
        


