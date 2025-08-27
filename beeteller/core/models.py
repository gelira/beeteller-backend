from django.db import models

class MessageStream(models.Model):
    ispb = models.CharField(max_length=8, db_index=True)
    interrupted = models.BooleanField(default=False)

class InteractionStream(models.Model):
    messageStream = models.ForeignKey(MessageStream, on_delete=models.PROTECT)
    interactionId = models.CharField(max_length=12, db_index=True)
    nextInteractionId = models.CharField(max_length=12, default='', db_index=True)
    ispb = models.CharField(max_length=8, db_index=True)
    readed = models.BooleanField(default=False)
    multipart = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['interactionId', 'ispb'],
                name='unique_interaction_id_for_ispb'
            )
        ]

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
    interactionStream = models.ForeignKey(
        InteractionStream,
        on_delete=models.SET_NULL,
        null=True
    )

    class Meta:
        ordering = ['dataHoraPagamento']

