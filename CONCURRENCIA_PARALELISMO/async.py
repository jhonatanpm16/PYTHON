import asyncio

async def task(name):
    print(f'starts {name}')
    await asyncio.sleep(3)
    print(f'ends {name}')
    
async def main():
    await asyncio.gather(
        task('Task A'),
        task('Task B')
    )
    
asyncio.run(main())