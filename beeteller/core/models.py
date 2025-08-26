from django.db import models

class MessageStream(models.Model):
    ispb = models.CharField(max_length=8, db_index=True)
    interrupted = models.BooleanField(default=False)

class PixMessage(models.Model):
    endToEndId = models.CharField(max_length=32, unique=True)
    valor = models.DecimalField(max_digits=50, decimal_places=2)
    pagadorNome = models.CharField(max_length=200)
    pagadorCpfCnpj = models.CharField(max_length=14)
    pagadorIspb = models.CharField(max_length=8)
    pagadorAgencia = models.CharField(max_length=20)
    pagadorContaTransacional = models.CharField(max_length=20)
    pagadorTipoConta = models.CharField(max_length=20)
    recebedorNome = models.CharField(max_length=200)
    recebedorCpfCnpj = models.CharField(max_length=14)
    recebedorIspb = models.CharField(max_length=8, db_index=True)
    recebedorAgencia = models.CharField(max_length=20)
    recebedorContaTransacional = models.CharField(max_length=20)
    recebedorTipoConta = models.CharField(max_length=20)
    campoLivre = models.TextField(blank=True)
    txId = models.CharField(max_length=35, unique=True)
    dataHoraPagamento = models.DateTimeField(db_index=True)

    class Meta:
        ordering = ['dataHoraPagamento']

