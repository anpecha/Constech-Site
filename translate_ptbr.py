from pathlib import Path

root = Path(r"d:\Constech-Site")
repls = {
    "About us": "Sobre nós",
    "About Us": "Sobre Nós",
    "Features": "Recursos",
    "Features & Overviews": "Recursos e Visão Geral",
    "Testimonials": "Depoimentos",
    "Pricing": "Produtos",
    "Contact": "Contato",
    "Contact Us": "Contate-nos",
    "Home": "Início",
    "Our Services": "Nossos Serviços",
    "Our Service": "Nosso Serviço",
    "Portfolio": "Portfólio",
    "Our Portfolio": "Nosso Portfólio",
    "Learn More": "Saiba mais",
    "Wonderful Support!": "Suporte excelente!",
    "Wonderful Support": "Suporte excelente",
    "Awesome Services!": "Serviços incríveis!",
    "Awesome Services": "Serviços incríveis",
    "Great & Talented Team!": "Equipe incrível e talentosa!",
    "Great & Talented Team": "Equipe incrível e talentosa",
    "View Our Portfolio": "Ver nosso portfólio",
    "Sign Up": "Solicitar",
    "per month": "por mês",
    "Our Clients": "Nossos Clientes",
    "Get best plans for Linkweb": "Encontre os melhores planos para sua empresa",
    "We Are Linkweb": "Somos a Constech",
    "Welcome to Linkweb": "Bem-vindo à Constech",
    "We thanks for all our awesome testimonials! There are hundreds of our happy customers! <br>Let's see what others say about Linkweb website template!": "Agradecemos a todos os clientes que confiaram em nosso trabalho. Confira o que eles dizem sobre a nossa parceria.",
    "We thanks for all our awesome testimonials! There are hundreds of our happy customers! <br>Let's see what others say about GoodWEB Solutions website template!": "Agradecemos a todos os clientes que confiaram em nosso trabalho. Confira o que eles dizem sobre a nossa parceria.",
    "We build professional website templates, web design projects, material designs and UI kits. <br>Some of our awesome completed projects in below.": "Criamos templates profissionais, projetos de design web, materiais e kits de interface. <br>Confira alguns dos nossos projetos concluídos abaixo.",
    "All": "Tudo",
    "Useful links": "Links Úteis",
    "Recent posts": "Postagens Recentes",
    "WordPress Installation": "Instalação WordPress",
    "Browser Compatible": "Compatibilidade com navegadores",
    "eCommerce Ready": "Pronto para eCommerce",
    "Easy to Customize": "Fácil de personalizar",
    "Limitless Colors": "Cores ilimitadas",
    "Lifetime Update": "Atualizações permanentes",
    "SEO Friendly": "SEO amigável",
    "Simple Clean Code": "Código limpo e simples",
    "Outstanding Landing Pages": "Páginas de destaque",
    "Beautiful SVG Font Icons": "Ícones SVG elegantes",
    "Build a Site In Few Minutes": "Crie seu site em poucos minutos",
    "Our Service unlimited solutions to all your business needs. in the installation package we prepare search engine optimization, social media support, we provide corporate identity and graphic design services.": "Oferecemos soluções completas para atender às necessidades do seu negócio, com otimização para mecanismos de busca, suporte em redes sociais e identidade visual.",
    "Our Service unlimited solutions to all your business needs. in the installation package we prepare search engine optimization, social media support, we provide corporate identity and graphic design services": "Oferecemos soluções completas para atender às necessidades do seu negócio, com otimização para mecanismos de busca, suporte em redes sociais e identidade visual.",
    "We thanks for all our awesome testimonials! There are hundreds of our happy customers! <br>Let's see what others say about Linkweb website template!": "Agradecemos a todos os clientes que confiaram em nosso trabalho. Confira o que eles dizem sobre a nossa parceria.",
    "Our Clients": "Nossos Clientes",
}

for f in root.glob("*.html"):
    text = f.read_text(encoding="utf-8", errors="ignore")
    original = text
    for old, new in repls.items():
        text = text.replace(old, new)
    if text != original:
        f.write_text(text, encoding="utf-8")
        print(f"updated {f.name}")
