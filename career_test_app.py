import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import webbrowser
import requests
from bs4 import BeautifulSoup
import time

class CareerTestApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Carreira Perfeita - Teste de Aptidão")
        self.root.geometry("900x700")
        self.root.configure(bg='#ffffff')
        
        
        # Dados do teste
        self.perguntas = [
            {
                "pergunta": "O que mais te motiva no trabalho?",
                "opcoes": [
                    ("Criar e inovar", "tecnologia"),
                    ("Ajudar pessoas", "saude"),
                    ("Resolver problemas", "engenharia"),
                    ("Liderar equipas", "gestao"),
                    ("Trabalhar com números", "financas")
                ]
            },
            {
                "pergunta": "Como preferes aprender coisas novas?",
                "opcoes": [
                    ("Lendo livros e manuais", "pesquisa"),
                    ("Praticando diretamente", "pratico"),
                    ("Vendo vídeos e tutoriais", "visual"),
                    ("Discutindo com outros", "social"),
                    ("Experimentando", "experimental")
                ]
            },
            {
                "pergunta": "Que tipo de ambiente de trabalho preferes?",
                "opcoes": [
                    ("Escritório silencioso", "escritorio"),
                    ("Equipa colaborativa", "equipa"),
                    ("Ao ar livre", "exterior"),
                    ("Trabalho remoto", "remoto"),
                    ("Ambiente dinâmico", "dinamico")
                ]
            },
            {
                "pergunta": "Qual é o teu maior medo profissional?",
                "opcoes": [
                    ("Ficar desatualizado", "atualizacao"),
                    ("Não conseguir ajudar", "ajuda"),
                    ("Falhar num projeto", "falha"),
                    ("Não ser respeitado", "respeito"),
                    ("Perder dinheiro", "dinheiro")
                ]
            },
            {
                "pergunta": "Como lidarias com um prazo apertado?",
                "opcoes": [
                    ("Focaria na tecnologia", "tecnologia"),
                    ("Pediria ajuda", "colaboracao"),
                    ("Organizaria tudo", "organizacao"),
                    ("Lideraria a equipa", "lideranca"),
                    ("Analisaria os riscos", "analise")
                ]
            }
        ]
        
        self.respostas = []
        self.pergunta_atual = 0
        self.pontuacoes = {}
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header moderno com gradiente
        header_frame = tk.Frame(self.root, bg='#f8f9fa', height=100)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # Container do header com padding
        header_container = tk.Frame(header_frame, bg='#f8f9fa')
        header_container.pack(fill='both', expand=True, padx=30, pady=15)
        
        title_label = tk.Label(header_container, text="🎯 Carreira Perfeita", 
                              font=('Segoe UI', 28, 'bold'), fg='#1a1a1a', bg='#f8f9fa')
        title_label.pack(side='left')
        
        subtitle_label = tk.Label(header_container, text="Descobre o teu caminho profissional ideal", 
                                 font=('Segoe UI', 11), fg='#6c757d', bg='#f8f9fa')
        subtitle_label.pack(side='right', padx=(0, 10))
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#ffffff')
        main_frame.pack(fill='both', expand=True, padx=40, pady=20)
        
        
        # Frame da pergunta com estilo moderno
        self.question_frame = tk.Frame(main_frame, bg='#ffffff', relief='flat', bd=0)
        self.question_frame.pack(fill='both', expand=True, pady=(0, 15))
        
        # Progresso
        progress_container = tk.Frame(self.question_frame, bg='#ffffff')
        progress_container.pack(fill='x', padx=0, pady=(0, 20))
        
        self.progress_var = tk.DoubleVar()
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TProgressbar", thickness=8, relief='flat', background='#007bff', 
                       troughcolor='#e9ecef', borderwidth=0)
        self.progress_bar = ttk.Progressbar(progress_container, variable=self.progress_var, 
                                          maximum=len(self.perguntas), style="TProgressbar")
        self.progress_bar.pack(fill='x', pady=(0, 8))
        
        self.progress_label = tk.Label(progress_container, text="Pergunta 1 de 5", 
                                      font=('Segoe UI', 10), bg='#ffffff', fg='#6c757d')
        self.progress_label.pack()
        
        # Pergunta
        question_container = tk.Frame(self.question_frame, bg='#f8f9fa', relief='flat', bd=0)
        question_container.pack(fill='x', pady=(0, 25))
        
        self.question_label = tk.Label(question_container, text="", 
                                      font=('Segoe UI', 16), bg='#f8f9fa', wraplength=750, 
                                      justify='center', fg='#212529', pady=25)
        self.question_label.pack(fill='x')
        
        # Opções
        self.options_frame = tk.Frame(self.question_frame, bg='#ffffff')
        self.options_frame.pack(fill='x', pady=10)
        
        # Botões de navegação
        nav_frame = tk.Frame(main_frame, bg='#ffffff')
        nav_frame.pack(fill='x', pady=(15, 0))
        
        self.prev_btn = tk.Button(nav_frame, text="← Anterior", command=self.pergunta_anterior,
                                 bg='#6c757d', fg='white', font=('Segoe UI', 11, 'bold'),
                                 relief='flat', bd=0, padx=25, pady=12, cursor='hand2',
                                 activebackground='#5a6268', activeforeground='white')
        self.prev_btn.pack(side='left')
        
        self.next_btn = tk.Button(nav_frame, text="Próximo →", command=self.proxima_pergunta,
                                 bg='#007bff', fg='white', font=('Segoe UI', 11, 'bold'),
                                 relief='flat', bd=0, padx=25, pady=12, cursor='hand2',
                                 activebackground='#0056b3', activeforeground='white')
        self.next_btn.pack(side='right')
        
        # Frame de resultados (inicialmente oculto)
        self.results_frame = tk.Frame(main_frame, bg='#ffffff', relief='flat', bd=0)
        
        # Iniciar o teste
        self.mostrar_pergunta()
        
    def mostrar_pergunta(self):
        if self.pergunta_atual >= len(self.perguntas):
            self.mostrar_resultados()
            return
            
        pergunta = self.perguntas[self.pergunta_atual]
        
        # Atualizar progresso
        self.progress_var.set(self.pergunta_atual + 1)
        self.progress_label.config(text=f"Pergunta {self.pergunta_atual + 1} de {len(self.perguntas)}")
        
        # Mostrar pergunta
        self.question_label.config(text=pergunta["pergunta"])
        
        # Limpar opções anteriores
        for widget in self.options_frame.winfo_children():
            widget.destroy()
        
        # Criar botões de opções com estilo moderno
        self.var_resposta = tk.StringVar()
        
        # Configurar estilo dos radio buttons
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TRadiobutton', 
                       background='#ffffff',
                       foreground='#212529',
                       font=('Segoe UI', 12),
                       focuscolor='none',
                       borderwidth=0,
                       relief='flat')
        
        for i, (opcao, valor) in enumerate(pergunta["opcoes"]):
            # Container para cada opção
            option_container = tk.Frame(self.options_frame, bg='#ffffff', relief='flat')
            option_container.pack(fill='x', pady=8, padx=0)
            
            radio = tk.Radiobutton(option_container, 
                                  text=opcao, 
                                  variable=self.var_resposta,
                                  value=valor, 
                                  font=('Segoe UI', 12),
                                  bg='#ffffff',
                                  fg='#212529',
                                  selectcolor='#ffffff',
                                  activebackground='#e9ecef',
                                  activeforeground='#212529',
                                  relief='flat',
                                  bd=0,
                                  padx=20,
                                  pady=12,
                                  cursor='hand2',
                                  wraplength=750,
                                  justify='left',
                                  command=self.selecionar_resposta)
            radio.pack(fill='x', anchor='w')
        
        # Atualizar botões de navegação
        self.prev_btn.config(state='normal' if self.pergunta_atual > 0 else 'disabled')
        self.next_btn.config(state='disabled')
        
    def selecionar_resposta(self):
        self.next_btn.config(state='normal')
        
    def proxima_pergunta(self):
        if not self.var_resposta.get():
            messagebox.showwarning("Atenção", "Por favor, seleciona uma opção!")
            return
            
        self.respostas.append(self.var_resposta.get())
        self.pergunta_atual += 1
        self.mostrar_pergunta()
        
    def pergunta_anterior(self):
        if self.pergunta_atual > 0:
            self.pergunta_atual -= 1
            if self.respostas:
                self.respostas.pop()
            self.mostrar_pergunta()
            
    def calcular_resultado(self):
        # Contar pontuações por área
        areas = {
            'tecnologia': 0,
            'saude': 0,
            'engenharia': 0,
            'gestao': 0,
            'financas': 0,
            'pesquisa': 0,
            'pratico': 0,
            'visual': 0,
            'social': 0,
            'experimental': 0,
            'escritorio': 0,
            'equipa': 0,
            'exterior': 0,
            'remoto': 0,
            'dinamico': 0,
            'atualizacao': 0,
            'ajuda': 0,
            'falha': 0,
            'respeito': 0,
            'dinheiro': 0,
            'colaboracao': 0,
            'organizacao': 0,
            'lideranca': 0,
            'analise': 0
        }
        
        for resposta in self.respostas:
            if resposta in areas:
                areas[resposta] += 1
                
        # Definir perfis de carreira
        perfis = {
            'Tecnologia/IT': areas['tecnologia'] + areas['pesquisa'] + areas['escritorio'] + areas['atualizacao'],
            'Saúde': areas['saude'] + areas['ajuda'] + areas['social'] + areas['colaboracao'],
            'Engenharia': areas['engenharia'] + areas['pratico'] + areas['experimental'] + areas['organizacao'],
            'Gestão': areas['gestao'] + areas['lideranca'] + areas['equipa'] + areas['respeito'],
            'Finanças': areas['financas'] + areas['analise'] + areas['dinheiro'] + areas['visual']
        }
        
        return max(perfis.items(), key=lambda x: x[1])
        
    def mostrar_resultados(self):
        # Esconder frame de perguntas
        self.question_frame.pack_forget()
        
        # Mostrar frame de resultados
        self.results_frame.pack(fill='both', expand=True)
        
        perfil, pontuacao = self.calcular_resultado()
        
        # Container dos resultados
        results_container = tk.Frame(self.results_frame, bg='#f8f9fa', relief='flat')
        results_container.pack(fill='both', expand=True, pady=20)
        
        # Título dos resultados
        results_title = tk.Label(results_container, text="🎉 Os Teus Resultados!", 
                                font=('Segoe UI', 24, 'bold'), bg='#f8f9fa', fg='#212529')
        results_title.pack(pady=(30, 20))
        
        # Card de resultado principal
        card_frame = tk.Frame(results_container, bg='#ffffff', relief='flat')
        card_frame.pack(fill='x', padx=40, pady=20)
        
        # Resultado principal
        result_label = tk.Label(card_frame, text=f"O teu perfil ideal é:", 
                              font=('Segoe UI', 14), bg='#ffffff', fg='#6c757d')
        result_label.pack(pady=(20, 5))
        
        profile_label = tk.Label(card_frame, text=perfil, 
                                font=('Segoe UI', 28, 'bold'), bg='#ffffff', fg='#007bff')
        profile_label.pack(pady=5)
        
        score_label = tk.Label(card_frame, text=f"Pontuação: {pontuacao}/4", 
                              font=('Segoe UI', 12), bg='#ffffff', fg='#6c757d')
        score_label.pack(pady=5)
        
        # Descrição do perfil
        descricoes = {
            'Tecnologia/IT': "Tens aptidão para trabalhar com tecnologia, programação, análise de dados e inovação digital.",
            'Saúde': "Tens vocação para ajudar pessoas, trabalhar em equipas de saúde e cuidar do bem-estar dos outros.",
            'Engenharia': "Tens capacidade para resolver problemas complexos, trabalhar com projetos e criar soluções práticas.",
            'Gestão': "Tens potencial para liderar equipas, tomar decisões estratégicas e gerir projetos.",
            'Finanças': "Tens aptidão para trabalhar com números, análise financeira e gestão de recursos."
        }
        
        desc_text = descricoes.get(perfil, "")
        desc_label = tk.Label(card_frame, text=desc_text, 
                             font=('Segoe UI', 12), bg='#ffffff', wraplength=700,
                             justify='center', fg='#495057', pady=15)
        desc_label.pack()
        
        # Botões de ação
        buttons_container = tk.Frame(results_container, bg='#f8f9fa')
        buttons_container.pack(pady=30)
        
        # Botão para buscar empregos
        jobs_btn = tk.Button(buttons_container, text="🔍 Procurar Empregos Disponíveis", 
                            command=self.buscar_empregos, bg='#28a745', fg='white',
                            font=('Segoe UI', 13, 'bold'), relief='flat', bd=0,
                            padx=30, pady=15, cursor='hand2',
                            activebackground='#218838', activeforeground='white')
        jobs_btn.pack(pady=10)
        
        # Botão para refazer teste
        retry_btn = tk.Button(buttons_container, text="🔄 Refazer Teste", 
                             command=self.reiniciar_teste, bg='#6c757d', fg='white',
                             font=('Segoe UI', 11, 'bold'), relief='flat', bd=0,
                             padx=25, pady=12, cursor='hand2',
                             activebackground='#5a6268', activeforeground='white')
        retry_btn.pack(pady=5)
        
    def buscar_empregos(self):
        # Criar nova janela para mostrar empregos
        jobs_window = tk.Toplevel(self.root)
        jobs_window.title("Empregos Disponíveis - Carreira Perfeita")
        jobs_window.geometry("950x700")
        jobs_window.configure(bg='#ffffff')
        
        # Header da janela
        header_frame = tk.Frame(jobs_window, bg='#f8f9fa', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="💼 Empregos Disponíveis", 
                              font=('Segoe UI', 20, 'bold'), bg='#f8f9fa', fg='#212529')
        title_label.pack(pady=20)
        
        # Nota informativa
        info_label = tk.Label(header_frame, 
                             text="ℹ️ Busca em tempo real no Net-Empregos.com", 
                             font=('Segoe UI', 9), bg='#f8f9fa', fg='#6c757d')
        info_label.pack()
        
        # Container principal
        main_container = tk.Frame(jobs_window, bg='#ffffff')
        main_container.pack(fill='both', expand=True, padx=30, pady=15)
        
        # Campo de busca
        search_frame = tk.Frame(main_container, bg='#ffffff')
        search_frame.pack(fill='x', pady=(0, 15))
        
        search_label = tk.Label(search_frame, text="Palavra-chave:", 
                               font=('Segoe UI', 11), bg='#ffffff', fg='#495057')
        search_label.pack(side='left', padx=(0, 10))
        
        self.search_entry = tk.Entry(search_frame, font=('Segoe UI', 11), width=40,
                                     relief='solid', bd=1, bg='#ffffff')
        self.search_entry.pack(side='left', padx=10, ipady=5)
        
        search_btn = tk.Button(search_frame, text="🔍 Buscar", command=self.executar_busca_empregos,
                              bg='#007bff', fg='white', font=('Segoe UI', 11, 'bold'),
                              relief='flat', bd=0, padx=20, pady=8, cursor='hand2',
                              activebackground='#0056b3', activeforeground='white')
        search_btn.pack(side='left')
        
        # Área de resultados
        self.jobs_text = scrolledtext.ScrolledText(main_container, font=('Segoe UI', 10), 
                                                  wrap=tk.WORD, height=30, relief='flat',
                                                  bg='#f8f9fa', fg='#212529', bd=0)
        self.jobs_text.pack(fill='both', expand=True)
        
        # Buscar automaticamente com base no perfil
        perfil, _ = self.calcular_resultado()
        termos_busca = {
            'Tecnologia/IT': 'programador desenvolvedor',
            'Saúde': 'enfermeiro médico',
            'Engenharia': 'engenheiro técnico',
            'Gestão': 'gestor coordenador',
            'Finanças': 'contabilista financeiro'
        }
        
        self.search_entry.insert(0, termos_busca.get(perfil, 'emprego'))
        self.executar_busca_empregos()
        
    def executar_busca_empregos(self):
        termo = self.search_entry.get()
        if not termo:
            messagebox.showwarning("Atenção", "Por favor, insere um termo de busca!")
            return
            
        self.jobs_text.delete(1.0, tk.END)
        self.jobs_text.insert(tk.END, "🔍 A buscar empregos no Net-Empregos.com...\n\n")
        self.jobs_text.insert(tk.END, "⏳ Isto pode demorar alguns segundos...\n\n")
        self.root.update()
        
        try:
            # Busca real de empregos
            empregos_encontrados = self.buscar_empregos_real(termo)
            
            self.jobs_text.delete(1.0, tk.END)
            
            if empregos_encontrados:
                self.jobs_text.insert(tk.END, f"📋 Empregos encontrados para '{termo}': {len(empregos_encontrados)} resultados\n\n")
                self.jobs_text.insert(tk.END, "=" * 70 + "\n\n")
                
                for i, emprego in enumerate(empregos_encontrados, 1):
                    self.jobs_text.insert(tk.END, f"{i}. {emprego['titulo']}\n")
                    if emprego.get('localizacao'):
                        self.jobs_text.insert(tk.END, f"   📍 Localização: {emprego['localizacao']}\n")
                    if emprego.get('empresa'):
                        self.jobs_text.insert(tk.END, f"   🏢 Empresa: {emprego['empresa']}\n")
                    if emprego.get('data'):
                        self.jobs_text.insert(tk.END, f"   📅 Data: {emprego['data']}\n")
                    if emprego.get('salario'):
                        self.jobs_text.insert(tk.END, f"   💰 {emprego['salario']}\n")
                    if emprego.get('descricao'):
                        self.jobs_text.insert(tk.END, f"   📝 {emprego['descricao']}\n")
                    if emprego.get('link'):
                        self.jobs_text.insert(tk.END, f"   🔗 Link: {emprego['link']}\n")
                    self.jobs_text.insert(tk.END, "\n" + "-" * 70 + "\n\n")
            else:
                self.jobs_text.insert(tk.END, f"❌ Não foram encontrados empregos para '{termo}'\n\n")
                self.jobs_text.insert(tk.END, "💡 Dicas:\n")
                self.jobs_text.insert(tk.END, "- Tenta termos mais genéricos (ex: 'programador' em vez de 'programador Python Django')\n")
                self.jobs_text.insert(tk.END, "- Verifica a tua conexão à internet\n")
                self.jobs_text.insert(tk.END, "- O site pode estar temporariamente indisponível\n")
                
        except Exception as e:
            self.jobs_text.delete(1.0, tk.END)
            self.jobs_text.insert(tk.END, f"❌ Erro ao buscar empregos: {str(e)}\n\n")
            self.jobs_text.insert(tk.END, "💡 Possíveis causas:\n")
            self.jobs_text.insert(tk.END, "- Problema de conexão à internet\n")
            self.jobs_text.insert(tk.END, "- O site mudou a estrutura HTML\n")
            self.jobs_text.insert(tk.END, "- O site bloqueou o acesso\n")
            
    def buscar_empregos_real(self, termo):
        """
        Busca empregos reais no site net-empregos.com
        Faz scraping da página de resultados de busca
        """
        empregos = []
        
        try:
            # Headers para simular navegador
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'pt-PT,pt;q=0.9,en;q=0.8',
                'Accept-Encoding': 'gzip, deflate',
                'Connection': 'keep-alive',
            }
            
            # URL de busca do net-empregos.com
            # Formato típico: https://www.net-empregos.com/search?q=termo
            termo_encoded = requests.utils.quote(termo)
            url = f"https://www.net-empregos.com/search?q={termo_encoded}"
            
            # Fazer requisição com timeout
            # Adicionar pequeno delay para não sobrecarregar o servidor
            time.sleep(1)
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Procurar por diferentes estruturas HTML possíveis
            # Tentar diferentes seletores comuns em sites de emprego
            
            # Padrão 1: Artigos ou divs com classe específica
            job_listings = soup.find_all(['article', 'div'], class_=lambda x: x and (
                'job' in x.lower() or 
                'vaga' in x.lower() or 
                'anuncio' in x.lower() or
                'oferta' in x.lower() or
                'emprego' in x.lower()
            ))
            
            # Padrão 2: Links que contenham texto do termo
            if not job_listings:
                job_listings = soup.find_all('a', href=lambda x: x and ('vaga' in x.lower() or 'anuncio' in x.lower() or 'emprego' in x.lower()))
            
            # Padrão 3: Listas (ul/ol) com itens de emprego
            if not job_listings:
                lists = soup.find_all(['ul', 'ol'], class_=lambda x: x and ('lista' in x.lower() or 'results' in x.lower()))
                if lists:
                    job_listings = lists[0].find_all('li')[:10]
            
            # Extrair informações de cada emprego
            for listing in job_listings[:10]:  # Limitar a 10 resultados
                try:
                    emprego = {}
                    
                    # Título (procurar em diferentes locais)
                    titulo_elem = listing.find(['h2', 'h3', 'h4', 'a', 'span'], class_=lambda x: x and ('title' in x.lower() or 'titulo' in x.lower()))
                    if not titulo_elem:
                        titulo_elem = listing.find('a')
                    if not titulo_elem:
                        titulo_elem = listing.find(['h2', 'h3', 'h4'])
                    
                    if titulo_elem:
                        emprego['titulo'] = titulo_elem.get_text(strip=True)
                    else:
                        continue  # Se não tem título, pular este item
                    
                    # Link
                    link_elem = listing.find('a', href=True)
                    if link_elem:
                        href = link_elem['href']
                        if href.startswith('/'):
                            emprego['link'] = f"https://www.net-empregos.com{href}"
                        elif href.startswith('http'):
                            emprego['link'] = href
                    
                    # Localização
                    localizacao_elem = listing.find(['span', 'div', 'p'], 
                                                   string=lambda x: x and any(cidade in x for cidade in ['Lisboa', 'Porto', 'Coimbra', 'Braga', 'Aveiro', 'Faro']))
                    if not localizacao_elem:
                        localizacao_elem = listing.find(['span', 'div'], class_=lambda x: x and ('location' in x.lower() or 'local' in x.lower() or 'cidade' in x.lower()))
                    if localizacao_elem:
                        emprego['localizacao'] = localizacao_elem.get_text(strip=True)
                    
                    # Empresa
                    empresa_elem = listing.find(['span', 'div'], class_=lambda x: x and ('empresa' in x.lower() or 'company' in x.lower()))
                    if empresa_elem:
                        emprego['empresa'] = empresa_elem.get_text(strip=True)
                    
                    # Data
                    data_elem = listing.find(['span', 'div'], class_=lambda x: x and ('date' in x.lower() or 'data' in x.lower() or 'time' in x.lower()))
                    if data_elem:
                        emprego['data'] = data_elem.get_text(strip=True)
                    
                    # Salário (procurar por termos relacionados)
                    salario_elem = listing.find(['span', 'div'], 
                                               string=lambda x: x and any(termo in x.lower() for termo in ['€', 'euro', 'salario', 'remuneracao']))
                    if salario_elem:
                        emprego['salario'] = salario_elem.get_text(strip=True)
                    
                    # Descrição (primeiro parágrafo ou texto principal)
                    descricao_elem = listing.find('p')
                    if not descricao_elem:
                        descricao_elem = listing.find(['div', 'span'], class_=lambda x: x and ('desc' in x.lower() or 'resumo' in x.lower()))
                    if descricao_elem:
                        desc_texto = descricao_elem.get_text(strip=True)
                        if len(desc_texto) > 200:
                            desc_texto = desc_texto[:200] + "..."
                        emprego['descricao'] = desc_texto
                    
                    # Adicionar ao resultado se tem pelo menos título
                    if emprego.get('titulo'):
                        empregos.append(emprego)
                        
                except Exception as e:
                    # Se houver erro ao processar um item, continua com o próximo
                    continue
            
            # Se não encontrou nada com os padrões acima, tentar extrair texto geral
            if not empregos:
                # Buscar todos os links que parecem ser de empregos
                all_links = soup.find_all('a', href=True)
                for link in all_links[:15]:
                    href = link.get('href', '')
                    text = link.get_text(strip=True)
                    
                    if text and len(text) > 10 and len(text) < 100:
                        if any(termo in text.lower() for termo in termo.lower().split()):
                            emp = {
                                'titulo': text,
                                'link': href if href.startswith('http') else f"https://www.net-empregos.com{href}"
                            }
                            empregos.append(emp)
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Erro de conexão: {str(e)}")
        except Exception as e:
            raise Exception(f"Erro ao fazer scraping: {str(e)}")
        
        return empregos[:10]  # Retornar até 10 resultados
        
        
    def reiniciar_teste(self):
        self.respostas = []
        self.pergunta_atual = 0
        self.results_frame.pack_forget()
        self.question_frame.pack(fill='both', expand=True)
        self.mostrar_pergunta()
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = CareerTestApp()
    app.run()

