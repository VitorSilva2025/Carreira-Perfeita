#!/usr/bin/env python3
"""
Script de instalação para a aplicação de teste de aptidão e carreira
Instala todas as dependências necessárias
"""

import subprocess
import sys
import os

def instalar_dependencia(package):
    """Instala uma dependência usando pip"""
    try:
        print(f"A instalar {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"OK: {package} instalado com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERRO ao instalar {package}: {e}")
        return False

def verificar_python():
    """Verifica se a versão do Python é adequada"""
    if sys.version_info < (3, 6):
        print("ERRO: Esta aplicacao requer Python 3.6 ou superior!")
        print(f"Versao atual: {sys.version}")
        return False
    print(f"OK: Python {sys.version.split()[0]} detectado!")
    return True

def main():
    print("Instalador da Aplicacao de Teste de Aptidao e Carreira")
    print("=" * 60)
    
    # Verificar Python
    if not verificar_python():
        return False
    
    # Lista de dependências
    dependencias = [
        "requests",
        "beautifulsoup4",
        "selenium"
    ]
    
    print(f"\nDependencias a instalar: {len(dependencias)}")
    for dep in dependencias:
        print(f"   - {dep}")
    
    print("\nA iniciar instalacao...")
    
    # Instalar cada dependência
    sucessos = 0
    for dep in dependencias:
        if instalar_dependencia(dep):
            sucessos += 1
    
    print("\n" + "=" * 60)
    print(f"Resultado: {sucessos}/{len(dependencias)} dependencias instaladas")
    
    if sucessos == len(dependencias):
        print("Instalacao concluida com sucesso!")
        print("\nProximos passos:")
        print("   1. Executa: python career_test_app.py")
        print("   2. Completa o teste de aptidao")
        print("   3. Explora os empregos disponiveis!")
        return True
    else:
        print("Algumas dependencias falharam. Verifica os erros acima.")
        print("\nDicas:")
        print("   - Certifica-te de que tens conexao a internet")
        print("   - Tenta executar como administrador se necessario")
        return False

if __name__ == "__main__":
    try:
        sucesso = main()
        input("\nPressiona Enter para sair...")
        sys.exit(0 if sucesso else 1)
    except KeyboardInterrupt:
        print("\n\nInstalacao cancelada pelo utilizador.")
        sys.exit(1)
    except Exception as e:
        print(f"\nErro inesperado: {e}")
        sys.exit(1)

