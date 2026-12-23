from lark import Transformer

class ParadoxTransformer(Transformer):
    def WORD(self, token):
        return str(token)

    def SIGNED_NUMBER(self, token):
        if "." in token:
            return float(token)
        else:
            return int(token)

    def ESCAPED_STRING(self, token):
        return token[1:-1]

    def OP(self, token):
        return str(token)

    def DYNAMIC(self, token):
        return str(token)

    def pair(self, children):
        key, op, value = children
        return {"key": key, "op": op, "value": value}

    def block(self, children):
        return list(children)

    def start(self, children):
        return list(children)
