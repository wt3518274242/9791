#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试我们的 asyncio 兼容性修复是否有效
"""
import asyncio
import sys
from aredis import StrictRedis
from aredis.pool import ConnectionPool
from aredis.connection import Connection
from aredis.pubsub import PubSub


print(f"Python 版本: {sys.version}")
print(f"测试 aredis 的 asyncio 兼容性...")


async def test_basic_init():
    """测试基本的初始化是否成功"""
    print("\n1. 测试基本的初始化...")
    
    # 测试 ConnectionPool 的初始化
    pool = ConnectionPool()
    print(f"   [OK] ConnectionPool 初始化成功")
    
    # 测试 Connection 的初始化
    conn = Connection()
    print(f"   [OK] Connection 初始化成功")
    
    # 测试 StrictRedis 的初始化
    r = StrictRedis()
    print(f"   [OK] StrictRedis 初始化成功")
    
    # 测试 PubSub 的初始化
    pubsub = PubSub(pool)
    print(f"   [OK] PubSub 初始化成功")
    
    return True


async def test_without_loop_param():
    """测试不提供 loop 参数时是否正常工作"""
    print("\n2. 测试不提供 loop 参数...")
    
    # 测试创建 StrictRedis 不提供 loop 参数
    r = StrictRedis(host='localhost', port=6379, db=0)
    print(f"   [OK] StrictRedis 不提供 loop 参数初始化成功")
    
    # 测试 connection_pool.loop 为 None 时的处理
    assert r.connection_pool.loop is None
    print(f"   [OK] connection_pool.loop 正确为 None")
    
    return True


def main():
    """主测试函数"""
    print("=" * 60)
    print("aredis asyncio 兼容性修复测试")
    print("=" * 60)
    
    try:
        # 运行测试
        result = asyncio.run(test_basic_init())
        if result:
            result = asyncio.run(test_without_loop_param())
        
        print("\n" + "=" * 60)
        print("[OK] 所有测试通过！")
        print("=" * 60)
        return 0
        
    except Exception as e:
        print(f"\n[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

