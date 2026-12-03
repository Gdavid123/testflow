取消已支付订单时，负金额应抛出 ValueError。订单状态和退款记录均应保持原样。零金额可以正常取消。

验收用例见 [测试 PR #1](https://github.com/Gdavid123/test/pull/1)。GitHub Actions 的必需检查名为 `actions/pr-quality`。
