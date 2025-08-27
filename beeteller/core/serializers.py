from rest_framework import serializers

from .models import PixMessage

def extract_obj(obj, preffix):
    return {
        'nome': getattr(obj, f'{preffix}Nome', ''),
        'cpfCnpj': getattr(obj, f'{preffix}CpfCnpj', ''),
        'ispb': getattr(obj, f'{preffix}Ispb', ''),
        'agencia': getattr(obj, f'{preffix}Agencia', ''),
        'contaTransacional': getattr(obj, f'{preffix}ContaTransacional', ''),
        'tipoConta': getattr(obj, f'{preffix}TipoConta', '')
    }

class PixMessageSerializer(serializers.ModelSerializer):
    pagador = serializers.SerializerMethodField()
    recebedor = serializers.SerializerMethodField()

    def get_pagador(self, obj):
        return extract_obj(obj, 'pagador')
    
    def get_recebedor(self, obj):
        return extract_obj(obj, 'recebedor')

    class Meta:
        model = PixMessage
        fields = [
            'endToEndId',
            'valor',
            'pagador',
            'recebedor',
            'campoLivre',
            'txId',
            'dataHoraPagamento'
        ]
        extra_kwargs = {
            'valor': {
                'coerce_to_string': False
            }
        }
