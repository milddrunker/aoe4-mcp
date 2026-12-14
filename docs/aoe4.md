# 帝国时代 4

## 两种观察方式

前台模式可以独立使用。Windows Steam 游戏进程为 RelicCardinal.exe 时，服务可返回截图。采用默认网格键位，模型根据截图选择有名称的快捷键、单击或拖框。没有向游戏进程写入内存的步骤。

可选的 [SCAR 脚本](../mods/aoe4/solo_economy.scar) 为自建的单人游戏模式补充经济数据，记录唯一人类玩家的游戏秒数、食物、木材、黄金、石料、人口和人口上限。它不在普通模式中自动加载，也不负责键鼠动作。仓库附的是脚本源码，需要用官方内容编辑器构建本地游戏模式。

## 加入 SCAR 脚本

1. 打开 Age of Empires IV Content Editor，新建一个本地 Game Mode，选择带示例的模板。保留该模式的初始化和胜利条件。
2. 把 solo_economy.scar 的两个函数复制到模式主 .scar 脚本的顶层。在已有的 Mod_OnInit 函数内增加一行 SGM_Start()。如果模板采用其他模块前缀，使用该模块对应的 OnInit 函数。不要定义第二个同名回调。
3. 在编辑器中构建，使用该本地模式启动仅一名人类的对局。不要发布或加入多人游戏。脚本每隔 2 秒取一次样，全部使用游戏提供的资源查询接口。
4. 在文档目录下的 My Games 文件夹找到游戏对应的 Logfiles，在本次启动的子目录打开 scarlog.txt，搜索标记 [SGM4:1]。核对采样与资源栏。若没有记录，先确认模式、脚本和日志输出，仍可仅使用截图。
5. 把 --scar-log 和这个文件的绝对路径放入 MCP 配置的参数数组。也可以指向 Logfiles 文件夹，自动选择最近更新的会话。优先指定文件，防止串局。观察结果中 data 是最后一条完整记录。stale_log 仅看文件更新时间，暂停、缓存以及其他日志更新都可能产生误导。

合成记录示例如下。

~~~
[SGM4:1] 78 125 50 40 25 8 15 END
~~~

## 试运行

用 town_center 移动镜头。再次观察，必要时左键选择城镇中心，确认已选中且可用后才执行 queue_villager。用 idle_villager 寻找空闲村民。选中后用 build_house 或 build_lumber_camp，再观察一次才左键选择地点。资源栏变化和建造队列可以用来核验结果。文明、年龄、地图与自定义布局可能改变快捷键含义。

## 参考与验收范围

- [官方键位](https://www.ageofempires.com/news/aoeiv-shortcuts-revealed/)、[建立模式](https://support.ageofempires.com/hc/en-us/articles/4420081112340-Creating-a-Game-Mode)、[脚本回调](https://support.ageofempires.com/hc/en-us/articles/4424274153620-Editing-a-Script)、[日志目录](https://support.ageofempires.com/hc/en-us/articles/4467678364052-Script-Debugging)
- [社区 SCAR API 类型](https://github.com/aoemods/AOE4-TSTL/tree/HEAD/types)
- 已用 Lua 5.1 模拟游戏函数测试日志写入逻辑，以及单人限制和解析器。没有在内容编辑器或真实游戏里测试过。若版本提供的 CT_Personnel、RT_Food 等常量不同，按编辑器自带的 SCAR 文档校对。
