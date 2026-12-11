import json,pathlib,hashlib
R=pathlib.Path(__file__).parent
legacy=json.loads((R/'legacy-content.json').read_text(encoding='utf8'))
articles=[x for x in legacy if not x['group'].startswith('书籍') and x['id']!='r0']
for x in articles:x.update(kind='knowledge',related=[])
books=[]
names=['货币崛起','Money Changes Everything','中国货币史','疯狂、惊恐和崩溃','这次不一样','时间的价格','美国货币史（1867—1960）','债务危机']
authors=['尼尔·弗格森','William N. Goetzmann','彭信威','金德尔伯格、阿利伯','卡门·莱因哈特、肯尼斯·罗格夫','爱德华·钱塞勒','米尔顿·弗里德曼、安娜·施瓦茨','瑞·达利欧']
for i,(name,author) in enumerate(zip(names,authors)):
 rows=[x for x in legacy if x['group']=='书籍 · '+name]
 chapters=[{'title':x['title'],'status':'pending'} for x in rows if x['title'][0].isdigit()]
 books.append({'id':'book-'+str(i+1),'title':name,'author':author,'chapters':chapters,'source':rows[0]['source'],'version':rows[0]['text'].split('\n')[0] if chapters else '待版权页确认版本','material':'需提供完整正文、版权页和目录','scope':'全部正文尚待总结','summaryIds':[]})
books[1].update(material='已取得出版社导论节选（14页）；仍缺第1—29章及结论正文',scope='导论已有简要总结；其余章节缺正文')
books[7].update(material='已取得桥水公开英文完整PDF（480页），无需重复提供；若希望按中文译本章节整理，可提供该译本',version='桥水公开2018年英文研究版，三部分独立编页',scope='导言已有简要总结；正文分节和案例尚待逐项阅读与总结')
intro=[{'id':'goetzmann-intro','bookId':'book-2','group':'书籍总结','title':'Money Changes Everything · 导论总结','kind':'summary','status':'已读正文 · 导论简要总结（不是全书总结）','text':'作者把金融理解为安排时间、风险与资本的技术：借贷使未来收入支持当前需要，投资把当前资源留给未来，保险则重新分配不确定性。契约和法律使这种合作能够超出亲属关系，进入陌生人组成的城市与市场。\n导论同时强调金融的两面性：它支持生产、知识传播和社会流动，也可能造成剥削、失衡与危机。中国和欧洲的不同路径提示，金融制度受社会环境塑造。全书把机构与契约，以及计算、记录和概率分析，作为相互联系的研究对象。','editorial':'编者辨析：这里呈现的是作者的研究立场，不等于已经证明每一次金融创新都改善社会福利。后续章节需要逐项检验其史料和因果解释。','question':'同一种融资工具，为什么可能同时扩大机会与造成新的风险？','source':'https://assets.press.princeton.edu/chapters/i11147.pdf','locator':'出版社导论节选，印刷页1—14；PDF页1—14','related':['r1','r4','r20']},{'id':'dalio-intro','bookId':'book-8','group':'书籍总结','title':'债务危机 · 导言总结','kind':'summary','status':'已读正文 · 导言简要总结（不是全书总结）','text':'达利欧从宏观投资者的实践出发，解释为何要研究自己未亲历的危机。他按当时可得的信息重建历史过程，再比较多次事件，提炼共同机制并检查个别差异。\n全书采用三种观察尺度：概括债务周期的框架、三个详细历史案例，以及48个案例的图表汇编。作者希望读者在概括与细节之间往返，既辨认反复出现的过程，也解释各次危机为何不同；他将此定位为供讨论的一种视角。','editorial':'编者辨析：历史分类和平均曲线本身不构成因果证明。阅读后续正文时，需要检查案例如何入选、哪些事件被排除，以及框架在哪些条件下不适用。','question':'用危机发生后的完整信息重建历史，可能怎样夸大当时的可预测性？','source':'https://www.bridgewater.com/big-debt-crises/principles-for-navigating-big-debt-crises-by-ray-dalio.pdf','locator':'第一部分导言，印刷页7—8；合并PDF页7—8','related':['r3','r7','r20']}]
articles.extend(intro)
for x in intro:next(b for b in books if b['id']==x['bookId'])['summaryIds'].append(x['id'])
payload={'version':2,'updated':'2026-12-11','articles':articles,'books':books,'legacyTitles':{x['id']:x['group']+' / '+x['title'] for x in legacy}}
(R/'content.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf8')
sources=[{'file':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size} for f in (R/'sources').glob('*.pdf')]
(R/'sources/manifest.json').write_text(json.dumps(sources,indent=2),encoding='utf8')
text='正文资料清单（2026-12-11）\n\n'
for b in books:text+=b['title']+'｜'+b['author']+'\n版本：'+b['version']+'\n材料：'+b['material']+'\n完成范围：'+b['scope']+'\n\n'
text+='可提供PDF、EPUB或清晰章节扫描件；请附版权页与目录。不同版本不混合编号。\n目前完成全书逐章总结：0/8。已编写：2篇导言简要总结。其余不能以目录或阅读提示充数。\n'
(R/'正文资料清单.txt').write_text(text,encoding='utf8')
