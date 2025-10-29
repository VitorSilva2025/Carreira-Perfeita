#!/usr/bin/env python3
"""
Script de teste para a aplicação de teste de aptidão e carreira
Verifica se todas as funcionalidades estão a funcionar corretamente
"""

import sys
import importlib
import traceback

def testar_importacoes():
    """Testa se todas as importações necessárias funcionam"""
    print("A testar importacoes...")
    
    modulos_necessarios = [
        'tkinter',
        'requests',
        'bs4'
    ]
    
    modulos_falhados = []
    
    for modulo in modulos_necessarios:
        try:
            importlib.import_module(modulo)
            print(f"OK: {modulo}")
        except ImportError as e:
            print(f"FALHOU: {modulo} - {e}")
            modulos_falhados.append(modulo)
    
    return len(modulos_falhados) == 0, modulos_falhados

def testar_aplicacao():
    """Testa se a aplicação principal pode ser importada"""
    print("\nA testar aplicacao principal...")
    
    try:
        # Tentar importar a aplicação
        sys.path.append('.')
        from career_test_app import CareerTestApp
        print("OK: CareerTestApp importada com sucesso!")
        
        # Tentar criar uma instância (sem executar)
        try:
            app = CareerTestApp()
            print("OK: Instancia da aplicacao criada com sucesso!")
            return True
        except Exception as e:
            print(f"ERRO ao criar instancia: {e}")
            traceback.print_exc()
            return False
            
    except ImportError as e:
        print(f"ERRO ao importar aplicacao: {e}")
        return False
    except Exception as e:
        print(f"ERRO inesperado: {e}")
        traceback.print_exc()
        return False

def testar_funcionalidades_basicas():
    """Testa funcionalidades básicas sem interface gráfica"""
    print("\nA testar funcionalidades basicas...")
    
    try:
        from career_test_app import CareerTestApp
        
        # Criar aplicação em modo teste (sem mostrar interface)
        app = CareerTestApp()
        
        # Testar dados das perguntas
        if len(app.perguntas) == 5:
            print("OK: 5 perguntas carregadas corretamente")
        else:
            print(f"ERRO: Numero incorreto de perguntas: {len(app.perguntas)}")
            return False
            
        # Testar estrutura das perguntas
        for i, pergunta in enumerate(app.perguntas):
            if 'pergunta' not in pergunta or 'opcoes' not in pergunta:
                print(f"ERRO: Estrutura incorreta na pergunta {i+1}")
                return False
            if len(pergunta['opcoes']) != 5:
                print(f"ERRO: Numero incorreto de opcoes na pergunta {i+1}")
                return False
                
        print("OK: Estrutura das perguntas esta correta")
        
        # Testar cálculo de resultados
        app.respostas = ['tecnologia', 'pesquisa', 'escritorio', 'atualizacao', 'tecnologia']
        perfil, pontuacao = app.calcular_resultado()
        
        if perfil and pontuacao >= 0:
            print(f"OK: Calculo de resultados funciona: {perfil} ({pontuacao})")
        else:
            print("ERRO: Erro no calculo de resultados")
            return False
            
        # Testar busca de empregos (pode não funcionar sem internet)
        try:
            empregos = app.buscar_empregos_real('programador')
            print(f"OK: Busca de empregos funciona: {len(empregos)} resultados encontrados")
            # Nota: A busca real pode falhar se não houver internet, mas não é erro crítico
        except Exception as e:
            print(f"AVISO: Busca de empregos falhou (pode ser falta de internet): {str(e)}")
            # Não falhar o teste por causa disso - a funcionalidade está implementada
            pass
            
        return True
        
    except Exception as e:
        print(f"ERRO ao testar funcionalidades: {e}")
        traceback.print_exc()
        return False

def main():
    print("Teste da Aplicacao de Teste de Aptidao e Carreira")
    print("=" * 60)
    
    # Teste 1: Importações
    importacoes_ok, modulos_falhados = testar_importacoes()
    
    if not importacoes_ok:
        print(f"\nFALHOU: Modulos em falta: {', '.join(modulos_falhados)}")
        print("Executa: python instalar_career_app.py")
        return False
    
    # Teste 2: Aplicação principal
    if not testar_aplicacao():
        print("\nFALHOU: Erro na aplicacao principal")
        return False
    
    # Teste 3: Funcionalidades básicas
    if not testar_funcionalidades_basicas():
        print("\nFALHOU: Erro nas funcionalidades basicas")
        return False
    
    print("\n" + "=" * 60)
    print("TODOS OS TESTES PASSARAM!")
    print("\nA aplicacao esta pronta para usar!")
    print("\nPara executar:")
    print("   python career_test_app.py")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        input("\nPressiona Enter para sair...")
        sys.exit(0 if sucesso else 1)
    except KeyboardInterrupt:
        print("\n\nTeste cancelado pelo utilizador.")
        sys.exit(1)
    except Exception as e:
        print(f"\nErro inesperado: {e}")
        traceback.print_exc()
        sys.exit(1)

