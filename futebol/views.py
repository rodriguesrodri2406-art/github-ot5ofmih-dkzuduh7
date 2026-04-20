from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django.db import models
from .models import Time, Jogador, Pelada, PeladaJogador
from .serializers import TimeSerializer, JogadorSerializer, PeladaSerializer, PeladaJogadorSerializer
from rest_framework.decorators import action
from rest_framework.response import Response

class TimeViewSet(viewsets.ModelViewSet):
    serializer_class = TimeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Time.objects.filter(criado_por=self.request.user)

    def perform_create(self, serializer):
        serializer.save(criado_por=self.request.user)

class JogadorViewSet(viewsets.ModelViewSet):
    serializer_class = JogadorSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Jogador.objects.filter(organizador=self.request.user)

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)

    def destroy(self, request, *args, **kwargs):
        # Soft delete requirement: desativar (soft delete)
        instance = self.get_object()
        instance.ativo = False
        instance.save()
        return Response(status=204)

class PeladaViewSet(viewsets.ModelViewSet):
    serializer_class = PeladaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pelada.objects.filter(organizador=self.request.user)

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)

    @action(detail=True, methods=['post'], url_path='jogadores')
    def adicionar_jogador(self, request, pk=None):
        pelada = self.get_object()
        jogador_id = request.data.get('jogador_id')
        
        # Get current max order
        max_order = PeladaJogador.objects.filter(pelada=pelada).aggregate(models.Max('ordem_chegada'))['ordem_chegada__max'] or 0
        
        pelada_jogador, created = PeladaJogador.objects.get_or_create(
            pelada=pelada,
            jogador_id=jogador_id,
            defaults={'ordem_chegada': max_order + 1}
        )
        
        serializer = PeladaJogadorSerializer(pelada_jogador)
        return Response(serializer.data, status=201 if created else 200)

    @action(detail=True, methods=['delete'], url_path='jogadores/(?P<jogador_id>[^/.]+)')
    def remover_jogador(self, request, pk=None, jogador_id=None):
        pelada = self.get_object()
        PeladaJogador.objects.filter(pelada=pelada, jogador_id=jogador_id).delete()
        return Response(status=204)

    @action(detail=True, methods=['put'], url_path='jogadores/reordenar')
    def reordenar_jogadores(self, request, pk=None):
        pelada = self.get_object()
        ordem = request.data.get('ordem') # List of jogador_ids in order
        
        for index, jogador_id in enumerate(ordem):
            PeladaJogador.objects.filter(pelada=pelada, jogador_id=jogador_id).update(ordem_chegada=index + 1)
            
        return Response({'message': 'Reordenado com sucesso'})

    @action(detail=True, methods=['put'], url_path='jogadores/confirmar-presenca')
    def confirmar_presenca(self, request, pk=None):
        pelada = self.get_object()
        jogador_id = request.data.get('jogador_id')
        confirmar = request.data.get('confirmar', True)
        
        PeladaJogador.objects.filter(pelada=pelada, jogador_id=jogador_id).update(presenca_confirmada=confirmar)
        return Response({'message': 'Presença atualizada'})

class PeladaJogadorViewSet(viewsets.ModelViewSet):
    queryset = PeladaJogador.objects.all()
    serializer_class = PeladaJogadorSerializer
    permission_classes = [IsAuthenticated]
