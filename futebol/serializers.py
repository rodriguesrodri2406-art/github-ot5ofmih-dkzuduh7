from rest_framework import serializers
from .models import Time, Jogador, Pelada, PeladaJogador

class TimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Time
        fields = '__all__'
        read_only_fields = ('criado_por',)

class JogadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jogador
        fields = '__all__'
        read_only_fields = ('organizador',)

class PeladaJogadorSerializer(serializers.ModelSerializer):
    jogador_nome = serializers.ReadOnlyField(source='jogador.nome')
    jogador_nivel = serializers.ReadOnlyField(source='jogador.nivel_estrelas')

    class Meta:
        model = PeladaJogador
        fields = '__all__'

class PeladaSerializer(serializers.ModelSerializer):
    inscritos = PeladaJogadorSerializer(many=True, read_only=True)
    
    class Meta:
        model = Pelada
        fields = '__all__'
        read_only_fields = ('organizador',)
