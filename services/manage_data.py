import os
import csv
from datetime import datetime

NOME_ARQUIVO = "agendamentos_academia.csv"

def registrar_agendamento(
    nome_aluno: str,
    telefone: str,
    tipo_servico: str,
    modalidade_ou_plano: str,
    data_preferencia: str,
    horario_preferencia: str,
    observacoes: str = ""
) -> str:
    """
    Salva um novo agendamento ou solicitação de matrícula da academia no arquivo CSV.

    Args:
        nome_aluno: Nome completo do aluno ou interessado.
        telefone: Telefone/WhatsApp para contato.
        tipo_servico: Tipo do atendimento (ex: 'Aula Experimental', 'Avaliação Física', 'Matrícula', 'Personal Trainer').
        modalidade_ou_plano: Modalidade escolhida (Musculação, Crossfit, Spinning, Pilates, Natação) ou Plano (Mensal, Trimestral, Anual).
        data_preferencia: Data desejada pelo aluno (ex: '10/12/2026').
        horario_preferencia: Horário desejado (ex: '18:30').
        observacoes: Restrições médicas, objetivos ou observações adicionais.

    Returns:
        Mensagem de confirmação para o assistente informar ao usuário.
    """
    arquivo_existe = os.path.exists(NOME_ARQUIVO)
    data_registro = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    colunas = [
        "Data_Registro",
        "Nome_Aluno",
        "Telefone",
        "Tipo_Servico",
        "Modalidade_Plano",
        "Data_Agendada",
        "Horario",
        "Observacoes",
        "Status"
    ]

    nova_linha = [
        data_registro,
        nome_aluno,
        telefone,
        tipo_servico,
        modalidade_ou_plano,
        data_preferencia,
        horario_preferencia,
        observacoes if observacoes else "Nenhuma",
        "Agendado"
    ]

    with open(NOME_ARQUIVO, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not arquivo_existe:
            writer.writerow(colunas)
        writer.writerow(nova_linha)

    return (
        f"Agendamento confirmado com sucesso para {nome_aluno} "
        f"({tipo_servico} - {modalidade_ou_plano}) no dia {data_preferencia} às {horario_preferencia}."
    )